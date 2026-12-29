"""Draw the coverage and recovered composition panel from the released tables."""
import csv
from normalized import RESULTS, SAMPLES, VERIFIED_RESULTS


def read(name, directory=RESULTS):
    with (directory / f"{name}.tsv").open() as f:
        return list(csv.DictReader(f, delimiter="\t"))


def draw():
    counts = [r for r in read("state_coverage", VERIFIED_RESULTS) if r["resolution"] == "broad"]
    fractions = {r["state"]: r for r in read("composition", VERIFIED_RESULTS) if r["denominator"] == "all"}
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 420">',
             '<rect width="920" height="420" fill="white"/>',
             '<g font-family="sans-serif" fill="#192d41" font-size="15">']

    def label(x, y, value, style=""):
        parts.append(f'<text x="{x}" y="{y}" {style}>{value}</text>')

    label(22, 34, "Recovered cortical cells by marker group", 'font-size="23" font-weight="bold"')
    label(22, 61, "GSE120960   /   E18.5   /   6,562 retained cells   /   two reviewed fetal units per genotype")
    label(22, 102, "Marker group")
    label(618, 102, "Het − WT (percentage points)")
    for i, sample in enumerate(SAMPLES):
        label(230 + 95*i, 102, sample, 'text-anchor="middle" font-weight="bold"')
    for j, row in enumerate(counts):
        y = 131 + 42*j
        state = row["state"]
        label(22, y+5, state.replace("_", " ").capitalize())
        for i, sample in enumerate(SAMPLES):
            x = 230 + 95*i
            n = int(row[sample])
            color = "#006c73" if i < 2 else "#bf5711"
            opacity = 0.06 + n / 1800
            parts.append(f'<rect x="{x-46}" y="{y-20}" width="92" height="39" fill="{color}" opacity="{opacity}"/>')
            label(x, y+5, f'{n} · {float(fractions[state][sample]):.1f}%', 'text-anchor="middle" font-size="13"')
        d = float(fractions[state]["Het_minus_WT"])
        x = 719 + 17*d
        parts.append(f'<rect x="{min(719,x)}" y="{y-7}" width="{abs(17*d)}" height="14" fill="#495f81"/>')
        label(820, y+5, f"{d:+.2f}")
    parts.append('<path d="M719 110V362" stroke="#192d41"/>')
    label(22, 394, "Cells · % of sample. Darker shading indicates more cells. Differences weight each sample equally.")
    parts.append("</g></svg>")
    (VERIFIED_RESULTS / "composition.svg").write_text("\n".join(parts) + "\n")


if __name__ == "__main__":
    draw()
