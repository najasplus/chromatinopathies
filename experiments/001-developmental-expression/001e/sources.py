import json
import re
from pathlib import Path

from fetch import get

api = "https://api.cellxgene.cziscience.com/curation/v1/collections"
get("ref5", api + "/ad2149fc-19c5-41de-8cfe-44710fbada73")
get("collections", api, 15000000)
for c in json.loads(Path("private/collections").read_text()):
    if (
        re.search(
            "prenatal|fetal|developing|developmental|gestation|brain development",
            c["name"] + " " + str(c["description"]),
            re.IGNORECASE,
        )
        and any(
            "nucleus" in d["suspension_type"]
            and "Homo sapiens" in str(d["organism"])
            and re.search(
                "cortex|cerebr|brain|neocort|cortical|gyrus|telencephalon",
                str(d["tissue"]),
            )
            for d in c["datasets"]
        )
        and c["collection_id"] != "ad2149fc-19c5-41de-8cfe-44710fbada73"
    ):
        get(c["collection_id"], api + "/" + c["collection_id"], 2000000)
for path in [
    "ref5",
    "ceb895f4-ff9f-403a-b7c3-187a9657ac2c",
    "0e9fd1d3-ef4c-47c6-a2e4-ef4bfadf7c79",
]:
    c = json.loads(Path("private/" + path).read_text())
    d = c["datasets"][0]
    get(
        "detail-" + path,
        api + "/" + c["collection_id"] + "/datasets/" + d["dataset_id"],
    )
get("home", "https://cellxgene.cziscience.com/", 1000000)
get("tos", "https://cellxgene.cziscience.com/tos", 1000000)
