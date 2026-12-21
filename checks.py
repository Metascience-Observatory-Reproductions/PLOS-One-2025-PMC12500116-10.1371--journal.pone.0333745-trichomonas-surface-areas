"""Consistency checks on S1 Dataset Table A that need no random-number generator.

Reads surface_areas.csv (transcribed from pone.0333745.s009.docx), figure_comparison.csv
(written by make_overlays.py) and the saved rngdetect screen outputs in screen/.
"""

import csv
import json
from pathlib import Path

import numpy as np
from scipy.stats import mannwhitneyu, spearmanr

HERE = Path(__file__).resolve().parent
COLS = ["1st experiment CPD", "1st experiment HMDS", "2nd experiment CPD",
        "2nd experiment HMDS", "3rd experiment CPD", "3rd experiment HMDS"]
rows = list(csv.DictReader(open(HERE / "surface_areas.csv", encoding="utf-8")))
text = {c: [r[c] for r in rows] for c in COLS}
val = {c: np.array([float(t.replace(",", ".")) for t in text[c]]) for c in COLS}
CPD = np.concatenate([val[c] for c in COLS if "CPD" in c])
HMDS = np.concatenate([val[c] for c in COLS if "HMDS" in c])
n = 0


def obs(title):
    global n
    n += 1
    print(f"\n{n}. {title}")


obs('Reported statistics (Results: HMDS "56.7 ± 23.4 µm²", CPD "48.9 ± 16.7 µm²")')
for name, x in (("CPD", CPD), ("HMDS", HMDS)):
    print(f"   all three experiments pooled, {name}: {x.mean():.2f} ± {x.std(ddof=1):.2f} (n = {len(x)})")
for name in ("CPD", "HMDS"):
    x = val[f"1st experiment {name}"]
    print(f"   1st experiment only, {name}: {x.mean():.2f} ± {x.std(ddof=1):.2f} (n = 50)")
print("   The reported figures match the pooled 150 values per group, which include the four")
print("   columns that replay.py reproduces.")

obs("Means of the generated columns against the 1st experiment")
for name in ("CPD", "HMDS"):
    m1 = val[f"1st experiment {name}"].mean()
    m2, m3 = val[f"2nd experiment {name}"].mean(), val[f"3rd experiment {name}"].mean()
    m23 = (m2 + m3) / 2
    print(f"   {name}: 1st {m1:.5f}; 2nd {m2:.5f}; 3rd {m3:.5f}; "
          f"mean of 2nd and 3rd (100 values) {m23:.5f}; difference from 1st {m23 - m1:+.5f}")
print("   So the pooled mean of all 150 values equals the 1st experiment's mean to within 0.001.")

obs("Statistical test (Fig 1D legend: \"**p < 0.01, Mann–Whitney U test\")")
u, p = mannwhitneyu(HMDS, CPD, alternative="two-sided")
print(f"   pooled 150 vs 150: U = {u:.0f}, two-sided p = {p:.2g}")
for e in ("1st", "2nd", "3rd"):
    u, p = mannwhitneyu(val[f"{e} experiment HMDS"], val[f"{e} experiment CPD"], alternative="two-sided")
    print(f"   {e} experiment alone, 50 vs 50: U = {u:.0f}, two-sided p = {p:.2g}")

obs("CPD and HMDS of the same experiment share their draws")
for e in ("1st", "2nd", "3rd"):
    c, h = val[f"{e} experiment CPD"], val[f"{e} experiment HMDS"]
    keep = h > 20.2
    rho = spearmanr(c[keep], h[keep])[0]
    print(f"   {e} experiment: Spearman correlation of CPD and HMDS across the {keep.sum()} rows with "
          f"HMDS > 20.2: {rho:.4f}")
for e in ("2nd", "3rd"):
    c, h = val[f"{e} experiment CPD"], val[f"{e} experiment HMDS"]
    keep = h > 20.2
    slope, icpt = np.polyfit(c[keep], h[keep], 1)
    resid = np.abs(h[keep] - (icpt + slope * c[keep])).max()
    print(f"   {e} experiment: HMDS = {icpt:.4f} + {slope:.5f} x CPD, largest residual {resid:.4f}")
print("   In the 2nd and 3rd experiments each HMDS value is a fixed linear function of the CPD value in")
print("   the same row (90.198 / 60.567 = %.5f); in the 1st experiment the rank correlation is"
      % (90.198 / 60.567))
print("   the one printed above.")

obs("HMDS cells printed as 20.123-20.128")
for c in ("1st experiment HMDS", "2nd experiment HMDS", "3rd experiment HMDS"):
    low = [(i + 1, text[c][i]) for i in range(50) if val[c][i] < 20.2]
    print(f"   {c}: {len(low)} cells {low}; smallest other value {val[c][val[c] >= 20.2].min():.3f}")
print("   replay.py checks that these nine are exactly the HMDS cells whose generated value is below")
print("   20.123 (generated 14.632-20.001).")

obs("Printing of the cells")
for c in COLS:
    commas = [i + 1 for i, t in enumerate(text[c]) if "," in t]
    other_nd = [(i + 1, t) for i, t in enumerate(text[c]) if len(t.replace(",", ".").split(".")[1]) != 3]
    print(f"   {c}: decimal comma in rows {commas or 'none'}; not three decimals: {other_nd or 'none'}")

obs("Ranges")
for c in COLS:
    print(f"   {c}: {val[c].min():.3f} - {val[c].max():.3f}")
print(f"   CPD map 20.45907 + 60.567 u covers [20.459, {20.45907 + 60.567:.3f}); "
      f"HMDS map 14.13374 + 90.198 u covers [14.134, {14.13374 + 90.198:.3f}).")

obs("Fig 1D compared with the S1 Dataset (figure_comparison.csv, from make_overlays.py)")
for r in csv.DictReader(open(HERE / "figure_comparison.csv", encoding="utf-8")):
    print(f"   {r['group']:5s} {r['statistic']:8s} read from figure {r['published_figure']:>6s}, "
          f"recomputed from file {r['recomputed_file']:>6s} (difference {r['difference']})")
print("   Calibration from the figure's 0 and 100 ticks, accuracy about ±0.2 µm².")

obs("Other columns and tables screened again (rngdetect, saved in screen/)")
for f in sorted((HERE / "screen").glob("*.json")):
    d = json.load(open(f, encoding="utf-8"))
    fams = sorted({h["family"] for h in d["hits"]})
    print(f"   {f.name.split('.csv')[0]}.csv: {d['n_sequences']} sequences tested; "
          f"columns with a match: {fams or 'none'}")
print("   The 1st experiment columns (decimal commas read as points), the 150 cytoneme lengths of")
print("   Table C and the rows of Tables B, D, E and F have no match.")
