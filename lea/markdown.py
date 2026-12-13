"""Conservative claim-candidate extraction for prose, lists and tables."""

import re
from urllib.parse import parse_qs, unquote, urlsplit

DOI = r"10\.\d{4,9}/[^\s<>\u201d\"|*]+"
IDENTIFIER = re.compile(
    rf"\b(?:PMID(?:\s*:\s*|\s+)(?:\*\*\d+\*\*|\d+\b)|PMC\d+|GSE\d+|(?:doi:\s*)?{DOI})", re.I
)
CITATION = re.compile(
    r"\[([^\[\]\n]+)\]\(<?(https?://(?:[^\s<>()]|\([^\s<>()]*\))+)>?(?:\s+\"[^\"]*\")?\)"
    r"|<(https?://[^<>\s]+)>|\[([^\[\]\n]+)\]\[([^\[\]\n]*)\]"
    r"|\[(\d+(?:\s*,\s*\d+|\s*[-–]\s*\d+)*)\]"
    r"|\[(@[^\[\]\n]+)\]|https?://[^\s<>\])]+",
    re.I,
)
DEFINITION = re.compile(r"^\s*\[([^\]]+)\]:\s*<?(\S+?)>?(?:\s|$)")
BIB_HEADING = re.compile(r"^(?:references|bibliography|works cited)$", re.I)
BOUNDARY = re.compile(r"([.!?][”’\"]?)(?=\s+|$)")
ABBREVIATION = re.compile(r"(?:\b(?i:et al|e\.g|i\.e|fig|ref|dr|vs|approx|cf)|\b[A-Z])\.$")
# The citation marker survives sentence splitting and cannot collide with normal Markdown.
MARKER = re.compile(r"\x00(\d+)\x00")


def identifier(value):
    """Return a canonical key; arbitrary URLs are retained for manual resolution."""
    value = value.strip()
    if value.startswith(("https://", "http://")):
        try:
            url = urlsplit(value)
        except ValueError:
            return f"url:{value}"
        path = unquote(url.path).strip("/")
        if url.hostname == "pubmed.ncbi.nlm.nih.gov" and re.fullmatch(r"\d+", path):
            return f"pmid:{path}"
        if url.hostname in ("www.ncbi.nlm.nih.gov", "pmc.ncbi.nlm.nih.gov"):
            pmid = re.fullmatch(r"pubmed/(\d+)", path)
            pmc = re.fullmatch(r"(?:pmc/)?articles/(PMC\d+)", path, re.I)
            geo = parse_qs(url.query).get("acc", [""])[0]
            if pmid:
                return f"pmid:{pmid[1]}"
            if pmc:
                return f"pmc:{pmc[1].upper()}"
            if path == "geo/query/acc.cgi" and re.fullmatch(r"GSE\d+", geo, re.I):
                return f"geo:{geo.upper()}"
        if url.hostname in ("doi.org", "dx.doi.org") or "/doi/" in f"/{path}":
            doi = re.search(DOI, path, re.I)
            if doi:
                return f"doi:{doi[0].lower()}"
        return f"url:{value}"

    value = re.sub(r"[\s*]", "", value).rstrip(".,;")
    while value.endswith(")") and value.count(")") > value.count("("):
        value = value[:-1].rstrip(".,;")
    pmid = re.fullmatch(r"PMID:?(\d+)", value, re.I)
    if pmid:
        return f"pmid:{pmid[1]}"
    if re.fullmatch(r"PMC\d+", value, re.I):
        return f"pmc:{value.upper()}"
    if re.fullmatch(r"GSE\d+", value, re.I):
        return f"geo:{value.upper()}"
    if re.fullmatch(DOI, value.removeprefix("doi:").removeprefix("DOI:"), re.I):
        return f"doi:{re.sub('^doi:', '', value, flags=re.I).lower()}"
    return f"unresolved:{value}"


def label_keys(label):
    label = label.strip().casefold()
    if re.fullmatch(r"\d+\s*[-–]\s*\d+", label):
        start, end = map(int, re.split("[-–]", label))
        if 0 <= end - start <= 100:
            return [str(n) for n in range(start, end + 1)]
    return [part.strip() for part in label.split(",")]


def _bibliography(lines):
    labels = {}
    excluded = set()
    level = None
    fence = None
    for number, line in enumerate(lines, 1):
        marker = re.match(r"^\s*(`{3,}|~{3,})", line)
        if marker:
            token = marker[1]
            if fence is None:
                fence = token
            elif token.startswith(fence) and not line[marker.end():].strip():
                fence = None
            continue
        if fence:
            continue
        heading = re.match(r"^(#{1,6})\s+(.+?)\s*#*$", line)
        if heading:
            if level is not None and len(heading[1]) <= level:
                level = None
            if BIB_HEADING.fullmatch(heading[2]):
                level = len(heading[1])
            continue
        definition = DEFINITION.match(line)
        if definition:
            labels.setdefault(definition[1].casefold(), []).append(
                (identifier(definition[2]), definition[2])
            )
            excluded.add(number)
        elif level is not None:
            entry = re.match(r"^\s*(?:\[(\d+)\]|(\d+)[.)])\s*(.+)", line)
            if entry:
                value = entry[3]
                anchors = [match[0] for match in IDENTIFIER.finditer(value)]
                links = [match[2] or match[3] or match[0] for match in CITATION.finditer(value)]
                links = [link for link in links if link.startswith(("https://", "http://"))]
                refs = [(identifier(item), item) for item in (links or anchors)]
                labels.setdefault(entry[1] or entry[2], []).extend(
                    refs or [(f"unresolved:{entry[1] or entry[2]}", value)]
                )
                excluded.add(number)
    return labels, excluded


def candidates(markdown):
    lines = markdown.splitlines()
    labels, excluded = _bibliography(lines)
    units, sources = [], {}
    paragraph = []
    section = ""
    fence = None
    table_header = None

    def flush():
        if not paragraph:
            return
        start, end = paragraph[0][0], paragraph[-1][0]
        block = " ".join(line.strip() for _, line in paragraph)
        citations = []

        def mark(refs, visible=""):
            keys = []
            for key, original in refs:
                if original not in sources.setdefault(key, []):
                    sources[key].append(original)
                keys.append(key)
            citations.append((keys, visible))
            return f"\x00{len(citations) - 1}\x00"

        def link(match):
            label, url, auto, display, alias, numeric, pandoc = match.groups()
            if url or auto or match[0].lower().startswith(("http://", "https://")):
                target = url or auto or match[0].rstrip(".,;")
                refs = [(identifier(target), target)]
                if label and IDENTIFIER.fullmatch(label):
                    key = identifier(label)
                    if key != refs[0][0]:
                        # Flag visible identifier conflicts; never silently trust the destination.
                        refs.append((f"unresolved:label-{key}", label))
                return mark(refs, label or target)
            keys = label_keys(numeric or pandoc or alias or display)
            return mark([pair for key in keys for pair in labels.get(
                key, [(f"unresolved:{key}", match[0])]
            )], match[0])

        marked = CITATION.sub(link, block)
        marked = IDENTIFIER.sub(lambda match: mark(
            [(identifier(match[0]), match[0])], match[0]
        ), marked)
        # A citation immediately following sentence punctuation stays with that sentence.
        marked = re.sub(
            r"([.!?][”’\"]?)\s*([ (]*\x00\d+\x00(?:[;, ]*\x00\d+\x00)*\)?)(?=\s|$)",
            r" \2\1", marked,
        )
        pieces = []
        offset = 0
        if not block.startswith("|"):
            for boundary in BOUNDARY.finditer(marked):
                if not ABBREVIATION.search(marked[max(offset, boundary.end() - 15):boundary.end()]):
                    pieces.append(marked[offset:boundary.end()])
                    offset = boundary.end()
        pieces.append(marked[offset:])
        local = []
        for piece in pieces:
            keys = list(dict.fromkeys(key for m in MARKER.finditer(piece)
                                      for key in citations[int(m[1])][0]))
            def display_marker(match):
                return citations[int(match[1])][1]
            # Preserve inline identifiers that can themselves be the object of a claim.
            clean = MARKER.sub("", piece)
            clean = re.sub(r"\([\s;,]*\)", "", clean)
            clean = re.sub(r"^[>\s|*-]+|[\s|]+$", "", clean)
            clean = re.sub(r"\s+([.,;!?])", r"\1", clean)
            if not re.search(r"[^\W\d_]", clean):
                visible = MARKER.sub(display_marker, piece).strip()
                if keys and re.search(r"[^\W\d_]{2,}\s+[^\W\d_]{2,}", visible):
                    local.append({"text": visible, "citations": keys,
                                  "text_with_identifiers": visible})
                    continue
                if local:
                    local[-1]["citations"] = list(dict.fromkeys(local[-1]["citations"] + keys))
                continue
            local.append({"text": clean, "citations": keys,
                          "text_with_identifiers": MARKER.sub(display_marker, piece).strip()})
        shared = list(dict.fromkeys(key for unit in local for key in unit["citations"]))
        for unit in local:
            unit.update(id=f"U{len(units) + 1:04d}", lines=[start, end], section=section,
                        nearby_citations=[key for key in shared if key not in unit["citations"]],
                        source_block=block)
            if table_header:
                unit["table_header"] = table_header
            units.append(unit)
        paragraph.clear()

    for number, line in enumerate(lines, 1):
        marker = re.match(r"^\s*(`{3,}|~{3,})", line)
        if marker:
            flush()
            token = marker[1]
            if fence is None:
                fence = token
            elif token.startswith(fence) and not line[marker.end():].strip():
                fence = None
            continue
        if fence or number in excluded:
            continue
        heading = re.match(r"^\s*#{1,6}\s+(.+)", line)
        if heading:
            flush()
            table_header = None
            section = heading[1]
            if not BIB_HEADING.fullmatch(section):
                paragraph.append((number, section))
                flush()
            continue
        stripped = line.strip()
        if not stripped or re.fullmatch(r"[-*_ ]{3,}", stripped):
            flush()
            table_header = None
            continue
        if re.fullmatch(r"[|:\- ]+", stripped) and "|" in stripped:
            continue
        if stripped.startswith("|") or re.match(r"^(?:[-+*]|\d+[.)])\s", stripped):
            flush()
        paragraph.append((number, line))
        if stripped.startswith("|"):
            if number < len(lines) and re.fullmatch(r"[|:\- ]+", lines[number].strip()) and (
                "|" in lines[number]
            ):
                table_header = stripped
            flush()
    flush()
    return units, sources
