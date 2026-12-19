"""Equal-donor exploratory summaries for a single tissue, label and gene."""
from statistics import median


def summarize(rows, minimum):
    if len({r["donor_id"] for r in rows}) != len(rows):
        raise ValueError("Repeated donor in stratum")
    eligible = [r for r in rows if r["n"] >= minimum]
    if len(eligible) < 3:
        return None
    result = {"minimum": minimum, "donors": len(eligible)}
    for name, numerator, denominator, scale in (
        ("percent", "positive", "n", 100), ("cpm", "counts", "library", 1e6),
        ("depth", "library", "n", 1)
    ):
        values = [scale * r[numerator] / r[denominator] for r in eligible]
        for fn in (min, median, max):
            result[f"{name}_{fn.__name__}"] = fn(values)
    return result
