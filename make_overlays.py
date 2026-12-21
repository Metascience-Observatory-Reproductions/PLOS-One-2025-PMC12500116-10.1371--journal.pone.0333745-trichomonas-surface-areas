"""Draw the S1 Dataset Table A values on the published Fig 1D and compare its bars and error bars
with the statistics recomputed from the file.

Fig 1D is a raster image in the article PDF (sources/10.1371--journal.pone.0333745.pdf, page 5).
The y axis is calibrated from two of the figure's own labelled ticks (0 and 100), measured on
the embedded image (2433 x 3447 px; about 6 px per PDF point). Nothing is fitted to the data.

Reads surface_areas.csv and compare.csv (from replay.py); writes
overlays/figure_1D_overlay.png and figure_comparison.csv.

    python make_overlays.py            # the overlay
    python make_overlays.py --ticks    # calibration check: marks at every labelled tick,
                                       # written to sources/ (not committed)
"""

import csv
import io
import sys
from pathlib import Path

import fitz  # PyMuPDF
import matplotlib
import numpy as np
from PIL import Image

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

HERE = Path(__file__).resolve().parent
PDF = HERE / "sources" / "10.1371--journal.pone.0333745.pdf"
PAGE = 4                       # 0-based: page 5 holds Fig 1

# y-axis calibration, pixel rows of the embedded figure image:
Y_TICK_0 = 855.0               # centre of the tick labelled "0" (rows 853-857)
Y_TICK_100 = 166.0             # centre of the tick labelled "100" (rows 164-168)
TICKS = [0, 25, 50, 75, 100]   # 25 and 75 are the unlabelled minor ticks
CAL_ACCURACY = 0.2             # +-1.4 px (1 px = 0.145 um2; JPEG line edges)

CROP = (1365, 0, 2433, 930)   # x0, y0, x1, y1 of panel D in the embedded image
COLS = ["1st experiment CPD", "1st experiment HMDS", "2nd experiment CPD",
        "2nd experiment HMDS", "3rd experiment CPD", "3rd experiment HMDS"]


def v2y(v):
    return Y_TICK_0 - (Y_TICK_0 - Y_TICK_100) * v / 100.0


def y2v(y):
    return (Y_TICK_0 - y) * 100.0 / (Y_TICK_0 - Y_TICK_100)


def load_image():
    doc = fitz.open(PDF)
    page = doc[PAGE]
    xref = max(page.get_images(), key=lambda im: im[2] * im[3])[0]
    return np.array(Image.open(io.BytesIO(doc.extract_image(xref)["image"])).convert("RGB"))


def bar_extent(img, colour):
    """x-range of a bar from its fill colour along a row below the dots (row 820)."""
    row = img[820].astype(int)
    if colour == "blue":
        m = (row[:, 2] > 150) & (row[:, 0] < 80) & (row[:, 1] < 80)
    else:
        m = (row[:, 1] > 150) & (row[:, 0] < 80) & (row[:, 2] < 80)
    xs = np.where(m)[0]
    return int(xs.min()), int(xs.max())


def horizontal_lines(img, x0, x1, frac):
    """Runs of rows (start, end) where at least `frac` of the pixels in [x0, x1] are black."""
    black = img[:, x0:x1 + 1].max(axis=2) < 90
    rows = np.where(black.mean(axis=1) >= frac)[0]
    runs, start = [], None
    for i, r in enumerate(rows):
        if start is None:
            start = r
        if i == len(rows) - 1 or rows[i + 1] != r + 1:
            runs.append((int(start), int(r)))
            start = None
    return runs


def main():
    img = load_image()
    data = {c: [] for c in COLS}
    for r in csv.DictReader(open(HERE / "surface_areas.csv", encoding="utf-8")):
        for c in COLS:
            data[c].append(float(r[c].replace(",", ".")))
    reproduced = {c: [False] * 50 for c in COLS}
    for r in csv.DictReader(open(HERE / "compare.csv", encoding="utf-8")):
        k = int(r["row"]) - 1
        for c in COLS[2:]:
            pub, gen = float(r[f"{c}_published"]), float(r[f"{c}_generated"])
            nd = len(r[f"{c}_published"].split(".")[1])
            reproduced[c][k] = round(gen, nd) == pub

    if "--ticks" in sys.argv:
        fig, ax = plt.subplots(figsize=(6, 5))
        ax.imshow(img[CROP[1]:CROP[3], CROP[0]:CROP[2]], extent=(CROP[0], CROP[2], CROP[3], CROP[1]))
        for t in TICKS:
            ax.plot([1490, 1530], [v2y(t)] * 2, color="red", lw=0.8)
        fig.savefig(HERE / "sources" / "figure_1D_tick_check.png", dpi=200)
        print("wrote sources/figure_1D_tick_check.png")
        return

    groups = [("CPD", "blue", [c for c in COLS if "CPD" in c]),
              ("HMDS", "green", [c for c in COLS if "HMDS" in c])]
    rows_out = []
    fig, axes = plt.subplots(1, 2, figsize=(15, 7))
    for ax in axes:
        ax.imshow(img[CROP[1]:CROP[3], CROP[0]:CROP[2]], extent=(CROP[0], CROP[2], CROP[3], CROP[1]))
        ax.set_xlim(CROP[0], CROP[2])
        ax.set_ylim(CROP[3], CROP[1])
        ax.axis("off")
    ax = axes[1]
    n_rep = n_all = 0
    worst = 0.0
    for name, colour, cols in groups:
        x0, x1 = bar_extent(img, colour)
        cx = (x0 + x1) / 2
        vals = np.concatenate([data[c] for c in cols])
        rep = np.concatenate([reproduced[c] for c in cols])
        mean, sd = vals.mean(), vals.std(ddof=1)
        # published bar top: the black border line across the bar (GraphPad draws the border
        # inside the bar, so the value is at the line's upper edge)
        top_run = min(r for r in horizontal_lines(img, x0 + 3, x1 - 3, 0.75) if 100 < r[0] < 845)
        bar_top = top_run[0]
        # error-bar caps: black lines across the central 100 px, other than the bar top;
        # the value is at the line's centre
        caps = [(a + b) / 2 for a, b in horizontal_lines(img, int(cx) - 50, int(cx) + 50, 0.6)
                if 100 < a < 845 and not (top_run[0] - 2 <= a <= top_run[1] + 2)]
        cap_hi, cap_lo = min(caps), max(caps)
        pub = {"mean": y2v(bar_top), "mean+SD": y2v(cap_hi), "mean-SD": y2v(cap_lo)}
        rec = {"mean": mean, "mean+SD": mean + sd, "mean-SD": mean - sd}
        for stat in pub:
            worst = max(worst, abs(pub[stat] - rec[stat]))
            rows_out.append({"panel": "Fig 1D", "group": name, "statistic": stat,
                             "published_figure": f"{pub[stat]:.2f}", "recomputed_file": f"{rec[stat]:.2f}",
                             "difference": f"{pub[stat] - rec[stat]:+.2f}",
                             "agrees_within_calibration": abs(pub[stat] - rec[stat]) <= CAL_ACCURACY,
                             "n_file_values": len(vals), "n_reproduced_cells": int(rep.sum())})
        n_rep += int(rep.sum())
        n_all += len(vals)
        # file values: dashes at each value's height; other cells left, reproduced cells right
        half = (x1 - x0) / 2
        for v, is_rep in zip(vals, rep):
            if is_rep:
                ax.plot([cx + 4, cx + half - 6], [v2y(v)] * 2, color="red", lw=0.6, alpha=0.9)
            else:
                ax.plot([x0 + 6, cx - 4], [v2y(v)] * 2, color="#00BFFF", lw=0.6, alpha=0.95)
        # recomputed mean and SD: open marker with caps
        ax.plot([x1 + 25] * 2, [v2y(mean - sd), v2y(mean + sd)], color="orange", lw=1.6)
        for yv in (mean - sd, mean + sd):
            ax.plot([x1 + 12, x1 + 38], [v2y(yv)] * 2, color="orange", lw=1.6)
        ax.plot([x1 + 25], [v2y(mean)], marker="o", mfc="none", mec="orange", mew=1.8, ms=8)
        ax.plot([x1 + 2, x1 + 48], [v2y(mean)] * 2, color="orange", lw=0.8, ls=":")
        ax.text(x1 + 52, v2y(mean), f"{mean:.2f} ± {sd:.2f}\n(n = {len(vals)})", fontsize=7,
                va="center", color="black")

    axes[0].set_title("Fig 1D as published", fontsize=10)
    axes[1].set_title(f"Fig 1D: bars and SD caps within {worst:.2f} µm² of the S1 Dataset mean ± SD;\n"
                      f"{n_rep} of {n_all} plotted values reproduced by NumPy seed 42 (red)", fontsize=10)
    handles = [plt.Line2D([], [], color="red", lw=1.5, label="S1 Dataset value reproduced by replay.py"),
               plt.Line2D([], [], color="#00BFFF", lw=1.5, label="other S1 Dataset value"),
               plt.Line2D([], [], color="orange", marker="o", mfc="none", lw=1.6,
                          label="mean ± SD recomputed from S1 Dataset")]
    axes[1].legend(handles=handles, loc="upper center", bbox_to_anchor=(0.5, 0.0), ncol=3, fontsize=8, framealpha=0.9)
    fig.tight_layout()
    (HERE / "overlays").mkdir(exist_ok=True)
    fig.savefig(HERE / "overlays" / "figure_1D_overlay.png", dpi=140)
    with open(HERE / "figure_comparison.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, list(rows_out[0]))
        w.writeheader()
        w.writerows(rows_out)
    for r in rows_out:
        print(f"{r['group']:5s} {r['statistic']:8s} figure {r['published_figure']:>6s}  "
              f"file {r['recomputed_file']:>6s}  diff {r['difference']}")
    print(f"wrote overlays/figure_1D_overlay.png and figure_comparison.csv "
          f"(calibration accuracy +-{CAL_ACCURACY} um2)")


if __name__ == "__main__":
    main()
