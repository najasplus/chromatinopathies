import csv
import io
import json
import re
from collections import Counter
from pathlib import Path

import h5py
import numpy as np

from fetch import cache, get


class Remote(io.RawIOBase):
    def __init__(self, asset):
        self.size = asset["filesize"]
        self.url = asset["url"]
        self.pos = 0

    def tell(self):
        return self.pos

    def seek(self, offset, whence=0):
        self.pos = [0, self.pos, self.size][whence] + offset
        return self.pos

    def readinto(self, buf):
        n = 0
        while n < len(buf) and self.pos < self.size:
            start = self.pos // 262144 * 262144
            size = min(262144, self.size - start)
            key = self.url.split("/")[-1] + "-" + str(start)
            block = get(key, self.url, size, start).read_bytes()
            part = block[self.pos - start : self.pos - start + len(buf) - n]
            buf[n : n + len(part)] = part
            self.pos += len(part)
            n += len(part)
        return n


def column(x):
    if isinstance(x, h5py.Group):
        codes = x["codes"][:]
        assert codes.min() >= 0
        return x["categories"].asstr()[:][codes]
    return x.asstr()[:] if x.dtype.kind in "OS" else x[:]


def read(path):
    d = json.loads(path.read_text())
    (asset,) = [a for a in d["assets"] if a["filetype"] == "H5AD"]
    with h5py.File(Remote(asset), "r") as f:
        cols = {
            k: column(f["obs"][k])
            for k in [
                "development_stage",
                "donor_id",
                "tissue",
                "disease",
                "cell_type",
                "is_primary_data",
            ]
        }
        if "Estimated_postconceptional_age_in_days" in f["obs"]:
            cols["days"] = column(f["obs/Estimated_postconceptional_age_in_days"])
        if "dev_PCW" in f["obs"]:
            cols["pcw"] = column(f["obs/dev_PCW"])
        assert len(cols["donor_id"]) == d["cell_count"]
        return cols


config = json.loads(Path("config.json").read_text())


def age_bounds(stage, days=None, pcw=None):
    if days is not None:
        return days // 7, days // 7
    if pcw is not None:
        return pcw, pcw
    match = re.fullmatch(r"(\d+)(?:st|nd|rd|th) week post-fertilization stage", stage)
    if match:
        # Permit both ordinal and completed-week interpretations for exclusion only.
        week = int(match[1])
        return week - 1, week
    return -1, -1


def lineage(label):
    if label == "oligodendrocyte precursor cell":
        return "opc"
    if label.endswith("neuron") or label == "Cajal-Retzius cell":
        return "neuron"
    if label == "committed oligodendrocyte precursor":
        return "committed"
    if label == "oligodendrocyte":
        return "unspecified_oligo"
    return "other"


def pairs(counts, n):
    return len(
        {
            d
            for (d, t, k), v in counts.items()
            if k == "opc" and v >= n and counts[d, t, "neuron"] >= n
        }
    )


def summarize(c, window):
    lo, hi = window
    counts = Counter()
    for i, stage in enumerate(c["development_stage"]):
        a, b = age_bounds(
            stage,
            c["days"][i] if "days" in c else None,
            c["pcw"][i] if "pcw" in c else None,
        )
        if (
            b < lo
            or a > hi
            or not c["is_primary_data"][i]
            or c["disease"][i] != "normal"
        ):
            continue
        donor = c["donor_id"][i]
        assert donor.lower() not in ("unknown", "", "unassigned")
        counts[donor, c["tissue"][i], lineage(c["cell_type"][i])] += 1
    donors = len({d for d, t, k in counts})
    # Independent vectorized cross-check of the donor ceiling.
    if "days" in c or "pcw" in c:
        w = c["days"] // 7 if "days" in c else c["pcw"]
        mask = (w >= lo) & (w <= hi)
    else:
        mask = np.array(
            [
                s.endswith(" week post-fertilization stage")
                and lo <= int(s.split()[0][:-2]) <= hi + 1
                for s in c["development_stage"]
            ]
        )
    mask &= c["is_primary_data"] & (c["disease"] == "normal")
    assert len(set(c["donor_id"][mask])) == donors and mask.sum() == sum(
        counts.values()
    )
    if (
        donors >= config["primary"][0]
        or pairs(counts, config["descriptive"][1]) >= config["descriptive"][0]
    ):
        raise RuntimeError("Reassess coverage and provenance before proceeding")
    return [
        donors,
        pairs(counts, config["primary"][1]),
        pairs(counts, config["descriptive"][1]),
        *[
            len({d for d, t, k in counts if k == stage})
            for stage in ("opc", "neuron", "committed", "unspecified_oligo")
        ],
    ]


def run():
    rows, sources = [], []
    for c in json.loads((cache / "collections").read_text()):
        key = c["collection_id"][:6]
        role = config["screen"].get(key, config["exclusions"].get(key))
        if not role:
            continue
        path = "ref5" if key == "ad2149" else c["collection_id"]
        full = json.loads((cache / path).read_text())
        assert full["collection_version_id"] == c["collection_version_id"]
        for d in full["datasets"]:
            detail = cache / ("detail-" + path)
            selected = (
                key in config["screen"]
                and d["dataset_version_id"]
                == json.loads(detail.read_text())["dataset_version_id"]
            )
            reason = (
                role
                if selected or key not in config["screen"]
                else "overlapping subset, no OPC"
            )
            sources.append(
                [
                    c["doi"],
                    c["collection_id"],
                    c["collection_version_id"],
                    d["dataset_id"],
                    d["dataset_version_id"],
                    d["schema_version"],
                    d["title"],
                    d["cell_count"],
                    "|".join(a["label"] for a in d["assay"]),
                    "|".join(d["suspension_type"]),
                    d["raw_data_location"],
                    reason,
                ]
            )
            if selected:
                cols = read(detail)
                for w in ("exact", "band"):
                    rows.append([role, w, *summarize(cols, config[w])])
    assert len(rows) == 6
    for name, header, data in [
        (
            "coverage",
            "source window donors pairs100 pairs30 opc neuron committed unspecified_oligo",
            rows,
        ),
        (
            "sources",
            "doi collection version dataset dataset_version schema title observations assay suspension raw screen",
            sources,
        ),
    ]:
        with open("results/" + name + ".csv", "w") as out:
            writer = csv.writer(out, lineterminator="\n")
            writer.writerow(header.split())
            writer.writerows(data)
    Path("results/decisions.json").write_text(
        json.dumps(
            {
                "stage": "A",
                "stop": "insufficient donor coverage",
                "H1": "untested",
                "H2": "untested",
                "H3": "untested",
                "H4": "untested",
            },
            indent=2,
        )
        + "\n"
    )


if __name__ == "__main__":
    run()
