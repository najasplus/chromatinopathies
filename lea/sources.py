"""Resolve cited identifiers and retain evidence from authoritative records."""

import base64
from datetime import datetime, timezone
from hashlib import sha256
from html.parser import HTMLParser
import json
import re
from pathlib import Path
import tempfile
from urllib.error import HTTPError, URLError
from urllib.parse import quote, urlencode
from urllib.request import HTTPRedirectHandler, Request, build_opener
import xml.etree.ElementTree as ET

EUROPE = "https://www.ebi.ac.uk/europepmc/webservices/rest"
CROSSREF = "https://api.crossref.org/works"
GEO = "https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi"
MAX_BYTES = 16 * 1024 * 1024


class RetrievalError(Exception):
    pass


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


class Snapshot:
    """A URL-keyed cache of public responses with retrieval timestamps and hashes."""

    def __init__(self, directory, offline=False, refresh=False, timeout=15):
        self.directory = Path(directory)
        self.directory.mkdir(parents=True, exist_ok=True)
        self.offline = offline
        self.refresh = refresh
        self.timeout = timeout
        self.opener = build_opener(NoRedirect())
        self.session = {}

    def fetch(self, url, requests):
        key = sha256(url.encode()).hexdigest()
        path = self.directory / f"{key}.json"
        try:
            if url in self.session:
                record = self.session[url]
            elif path.exists() and not self.refresh:
                record = json.loads(path.read_text(encoding="utf-8"))
            elif self.offline:
                raise RetrievalError("Response absent from offline snapshot")
            else:
                record = self.download(url)
                with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", delete=False,
                                                 dir=self.directory) as output:
                    json.dump(record, output)
                Path(output.name).replace(path)
            body = base64.b64decode(record["body"], validate=True)
            if record["url"] != url or sha256(body).hexdigest() != record["sha256"]:
                raise RetrievalError("Snapshot integrity check failed")
            self.session[url] = record
            requests.append({k: record[k] for k in ("url", "status", "sha256", "retrieved_at")})
            if record["status"] == 404:
                return None
            if record["status"] != 200:
                raise RetrievalError(f"HTTP {record['status']}")
            return body
        except (OSError, ValueError, KeyError, TypeError, RetrievalError) as error:
            requests.append({"url": url, "error": str(error)})
            raise RetrievalError(str(error)) from error

    def download(self, url):
        request = Request(url, headers={"User-Agent": "LiteratureEvidenceAuditor/0.1"})
        try:
            with self.opener.open(request, timeout=self.timeout) as response:
                body = response.read(MAX_BYTES + 1)
                status = response.status
        except HTTPError as error:
            with error:
                status, body = error.code, b""
            if status != 404:
                raise RetrievalError(f"HTTP {status}") from error
        except (URLError, OSError) as error:
            raise RetrievalError(str(error)) from error
        if len(body) > MAX_BYTES:
            raise RetrievalError("Response exceeded the size limit")
        return {"url": url, "status": status, "retrieved_at": datetime.now(timezone.utc).isoformat(),
                "sha256": sha256(body).hexdigest(), "body": base64.b64encode(body).decode("ascii")}


class ClinGenPage(HTMLParser):
    """Read only the assertion permalink and gene–disease heading."""

    def __init__(self):
        super().__init__()
        self.links = []
        self.headings = []
        self.in_heading = False

    def handle_starttag(self, tag, attrs):
        fields = dict(attrs)
        if tag == "input" and fields.get("type") == "hidden" and fields.get("name") == "link":
            self.links.append(fields.get("value"))
        if tag == "h3" and not attrs:
            self.in_heading = True
            self.headings.append("")

    def handle_data(self, data):
        if self.in_heading:
            self.headings[-1] += data

    def handle_endtag(self, tag):
        if tag == "h3":
            self.in_heading = False


class PlainText(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts = []

    def handle_data(self, data):
        self.parts.append(data)

    def handle_starttag(self, tag, attrs):
        if tag.split(":")[-1] in {"p", "br", "sec", "title"}:
            self.parts.append(" ")


def plain(markup):
    parser = PlainText()
    parser.feed(markup or "")
    return " ".join("".join(parser.parts).split())


def xml_text(node):
    return " ".join("".join(node.itertext()).split())


def passages_from_jats(raw, pmcid):
    # JATS may contain a DOCTYPE declaration. Reject internal entities explicitly.
    if b"<!ENTITY" in raw.upper():
        raise ValueError("Unexpected XML entity declaration")
    root = ET.fromstring(raw)
    if root.tag != "article":
        raise ValueError("Expected one JATS article")
    meta = root.find("./front/article-meta")
    if meta is None:
        raise ValueError("Missing JATS article metadata")
    ids = {node.get("pub-id-type"): xml_text(node) for node in meta.findall("article-id")}
    declared_pmc = ids.get("pmc") or ids.get("pmcid") or ""
    if not declared_pmc or declared_pmc.upper().removeprefix("PMC") != pmcid.removeprefix("PMC"):
        raise ValueError("Full-text article identifier did not match")

    def paragraphs(container, path):
        for index, node in enumerate(container, 1):
            location = f"{path}/{node.tag}[{index}]"
            if node.tag == "p":
                yield (location, xml_text(node))
            elif node.tag == "sec":
                title = node.find("title")
                section = xml_text(title) if title is not None else "Untitled section"
                yield from paragraphs(node, f"{location} {section}")

    body = root.find("body")
    values = list(paragraphs(body, "body")) if body is not None else []
    flags = publication_flags(root.get("article-type", ""))
    for item in meta.findall("related-article"):
        flags.extend(publication_flags(item.get("related-article-type", "")))
    return values, flags


def publication_flags(value):
    value = value.lower()
    return [label for token, label in (
        ("retract", "retraction"), ("withdraw", "withdrawal"),
        ("expression of concern", "expression_of_concern"),
        ("expression-of-concern", "expression_of_concern"),
        ("correction", "correction"), ("erratum", "correction"),
        ("preprint", "preprint"),
    ) if token in value]


def epmc_match(row, kind, value):
    if kind == "pmid":
        return row.get("source") == "MED" and str(row.get("id")) == value
    if kind == "pmc":
        return row.get("pmcid") == value or (row.get("source") == "PMC" and row.get("id") == value)
    return str(row.get("doi", "")).lower() == value


def resolve(key, original, snapshot):
    result = {"id": key, "original": original, "identity": "unresolved", "metadata": {},
              "requests": [], "passages": [], "flags": [], "notes": []}
    kind, value = key.split(":", 1)
    clingen = kind == "url" and re.fullmatch(
        r"https://search\.clinicalgenome\.org/kb/gene-validity/CGGV%3Aassertion_"
        r"[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}(?:-\d{4}-\d{2}-\d{2}T\d{6}\.\d{3}Z)?", value
    )
    if not clingen and kind not in {"doi", "pmid", "pmc", "geo"}:
        result["notes"].append("Identifier or source requires manual resolution")
        return result

    def read(url, parse, empty):
        try:
            raw = snapshot.fetch(url, result["requests"])
            return parse(raw) if raw is not None else empty
        except (RetrievalError, ValueError, TypeError, AttributeError, KeyError, ET.ParseError) as error:
            result["notes"].append(f"{url} — {error}")
            return empty

    def add(tier, location, content, url):
        if content:
            result["passages"].append({"id": f"P{len(result['passages']) + 1:04d}",
                                       "tier": tier, "location": location, "text": content,
                                       "url": url})

    def add_metadata(url):
        for field, value in result["metadata"].items():
            if value:
                add("bibliographic_record", field, str(value), url)

    if clingen:
        page = ClinGenPage()
        page.feed(read(value, lambda body: body.decode("utf-8"), ""))
        page.close()
        if page.links == [value] and len(page.headings) == 1 and " - " in page.headings[0]:
            result["identity"] = "verified"
            result["metadata"]["title"] = page.headings[0].strip()
            add_metadata(value)
        else:
            result["notes"].append("No unique matching ClinGen assertion link and heading")
        return result

    if kind == "geo":
        url = f"{GEO}?" + urlencode({"acc": value, "targ": "self", "view": "brief", "form": "text"})
        raw = read(url, lambda body: body.decode("utf-8"), "")
        if f"^SERIES = {value}" in raw.splitlines() and (
            f"!Series_geo_accession = {value}" in raw.splitlines()
        ):
            result["identity"] = "verified"
            for index, line in enumerate(raw.splitlines(), 1):
                if line.startswith("!Series_") and " = " in line:
                    field, content = line.split(" = ", 1)
                    if field == "!Series_title":
                        result["metadata"]["title"] = content
                    add("dataset_record", f"SOFT line {index} {field}", content, url)
        elif raw:
            result["notes"].append("No exact public Series identity in the GEO record")
        else:
            result["notes"].append("No Series record retrieved from GEO")
        return result

    if kind == "doi":
        url = f"{CROSSREF}/{quote(value, safe='')}"
        crossref = read(url, lambda body: json.loads(body)["message"], {})
        if str(crossref.get("DOI", "")).lower() == value:
            result["identity"] = "verified"
            result["metadata"] = {"title": next(iter(crossref.get("title", [])), ""),
                                  "doi": value, "publication_type": crossref.get("type")}
            date = next(iter(crossref.get("issued", {}).get("date-parts", [])), [])
            if date:
                result["metadata"]["publication_year"] = date[0]
            result["metadata"]["authors"] = "; ".join(
                " ".join(filter(None, (author.get("given"), author.get("family"), author.get("name"))))
                for author in crossref.get("author", [])
            )
            add_metadata(url)
            add("abstract", "Crossref deposited abstract", plain(crossref.get("abstract")), url)
            if crossref.get("type") == "posted-content":
                result["flags"].append("preprint_or_posted_content")
            for field in ("update-to", "updated-by"):
                for update in crossref.get(field, []):
                    result["flags"].extend(publication_flags(update.get("type", "")))
        elif crossref:
            result["notes"].append("Crossref returned a different DOI")
        else:
            result["notes"].append("No exact Crossref DOI record retrieved")

    query = {"pmid": f"EXT_ID:{value} AND SRC:MED", "pmc": f"PMCID:{value}",
             "doi": f'DOI:"{value}"'}[kind]
    url = f"{EUROPE}/search?" + urlencode({"query": query, "resultType": "core",
                                           "format": "json", "pageSize": 100})
    rows = read(url, lambda body: json.loads(body)["resultList"]["result"], [])
    matches = [row for row in rows if epmc_match(row, kind, value)]
    if not matches:
        status = next((request.get("status") for request in reversed(result["requests"])
                       if request["url"] == url), None)
        if status == 200 and not rows and not any(note.startswith(url) for note in result["notes"]):
            result["notes"].append("Europe PMC returned zero records for this identifier")
            crossref_missing = any(request.get("status") == 404 and
                                    request["url"].startswith(CROSSREF)
                                    for request in result["requests"])
            if result["identity"] != "verified" and (kind != "doi" or crossref_missing):
                result["identity"] = "not_found_in_selected_services"
        else:
            result["notes"].append("No exact Europe PMC identity retrieved")
            if rows and result["identity"] != "verified":
                result["identity"] = "identifier_mismatch"
        return result

    preferred = [row for row in matches if row.get("source") == "MED"] or matches
    if len(preferred) != 1:
        result["notes"].append("Multiple exact Europe PMC records require disambiguation")
        if result["identity"] != "verified":
            result["identity"] = "ambiguous"
        return result
    row = preferred[0]
    result["identity"] = "verified"
    result["metadata"].update({field: row[field] for field in
                               ("title", "pmid", "pmcid", "doi", "pubYear", "authorString", "pubType")
                               if row.get(field)})
    result["flags"].extend(publication_flags(row.get("pubType", "")))
    if row.get("source") == "PPR":
        result["flags"].append("preprint")
    for correction in row.get("commentCorrectionList", {}).get("commentCorrection", []):
        result["flags"].extend(publication_flags(correction.get("type", "")))
    add_metadata(url)
    add("abstract", "Europe PMC abstract", plain(row.get("abstractText")), url)
    pmcid = row.get("pmcid") or (value if kind == "pmc" else "")
    if pmcid and pmcid.startswith("PMC") and pmcid[3:].isdigit():
        url = f"{EUROPE}/{pmcid}/fullTextXML"
        parsed, flags = read(url, lambda body: passages_from_jats(body, pmcid), ([], []))
        if not parsed:
            result["notes"].append("No full-text body paragraphs retrieved")
        result["flags"].extend(flags)
        for location, content in parsed:
            add("full_text", location, content, url)
    else:
        result["notes"].append("No linked PMC full-text identifier")
    result["flags"] = sorted(set(result["flags"]))
    return result
