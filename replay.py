"""Regenerate the 2nd- and 3rd-experiment surface areas of S1 Dataset Table A (values behind
Fig 1D) from NumPy's legacy generator seeded with 42, and compare every cell.

The program the stream positions imply:

    np.random.seed(42)
    u = np.random.rand(100)                 # draws 0-49: 2nd experiment, 50-99: 3rd experiment
    CPD  = 20.45907 + 60.567 * u            # both CPD columns
    HMDS = 14.13374 + 90.198 * u            # both HMDS columns, same draws as CPD

Published cells are printed with three decimals (one cell with two). A cell counts as reproduced
when the generated value, rounded to the printed number of decimals, equals the printed value.
Ten cells of these four columns are not reproduced; they are listed in NOT_REPRODUCED below,
and the script fails if any other cell differs or if one of these ten starts to match.

Writes compare.csv (published, generated, diff for every cell of the four columns).
Needs only NumPy.
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent

# the generating recipe ------------------------------------------------------------------
SEED = 42
CPD_A, CPD_B = 20.45907, 60.567      # CPD   = 20.45907 + 60.567 * u
HMDS_A, HMDS_B = 14.13374, 90.198    # HMDS  = 14.13374 + 90.198 * u

rs = np.random.RandomState(SEED)
u = rs.random_sample(100)             # same as np.random.seed(42); np.random.rand(100)

GENERATED = {
    '2nd experiment CPD': CPD_A + CPD_B * u[0:50],
    '2nd experiment HMDS': HMDS_A + HMDS_B * u[0:50],
    '3rd experiment CPD': CPD_A + CPD_B * u[50:100],
    '3rd experiment HMDS': HMDS_A + HMDS_B * u[50:100],
}
DRAWS = {'2nd experiment CPD': (0, 49), '2nd experiment HMDS': (0, 49),
         '3rd experiment CPD': (50, 99), '3rd experiment HMDS': (50, 99)}

# cells of these columns that the recipe does not reproduce (column, table row 1-50):
# nine HMDS cells printed as 20.123-20.128 where the recipe gives a value below 20.123, and
# one CPD cell printed as 56.860 where the recipe gives 56.867.
LOW_HMDS = {('2nd experiment HMDS', r) for r in (7, 11, 30, 33, 43)} | \
           {('3rd experiment HMDS', r) for r in (9, 23, 34, 49)}
OTHER = {('2nd experiment CPD', 9)}
NOT_REPRODUCED = LOW_HMDS | OTHER


def parse(text):
    """Printed cell -> (value, decimals). A decimal comma ('68,015') is read as a point."""
    t = text.strip().replace(',', '.')
    return float(t), (len(t.split('.')[1]) if '.' in t else 0)


rows = list(csv.DictReader(open(HERE / 'surface_areas.csv', encoding='utf-8')))
assert len(rows) == 50

out = []
tally = {c: [0, 0] for c in GENERATED}
unexpected = []
for k, r in enumerate(rows):
    row = int(r['row'])
    rec = {'row': row, '2nd experiment draw': k, '3rd experiment draw': 50 + k}
    for col, gen in GENERATED.items():
        pub, nd = parse(r[col])
        g = float(gen[k])
        ok = round(g, nd) == pub
        d = pub - g
        rec[f'{col}_published'] = repr(pub)
        rec[f'{col}_generated'] = repr(g)
        rec[f'{col}_diff'] = '0' if d == 0 else f'{d:.2e}'
        listed = (col, row) in NOT_REPRODUCED
        if listed:
            if ok:
                unexpected.append(f'{col} row {row}: listed as not reproduced but matches')
            elif (col, row) in LOW_HMDS and not (g < 20.123 and 20.123 <= pub <= 20.128):
                unexpected.append(f'{col} row {row}: not a low HMDS cell')
            continue
        tally[col][1] += 1
        if ok:
            tally[col][0] += 1
        else:
            unexpected.append(f'{col} row {row}: published {r[col]}, generated {g:.6f}')
    out.append(rec)

# every HMDS cell whose generated value is below 20.123 is one of the nine low cells
for col in ('2nd experiment HMDS', '3rd experiment HMDS'):
    for k, g in enumerate(GENERATED[col]):
        if g < 20.123 and (col, k + 1) not in LOW_HMDS:
            unexpected.append(f'{col} row {k + 1}: generated {g:.3f} < 20.123 but printed as generated')

with open(HERE / 'compare.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

print('S1 Dataset, Table A (values behind Fig 1D): NumPy RandomState(42), random_sample()')
for col in GENERATED:
    a, b = (CPD_A, CPD_B) if 'CPD' in col else (HMDS_A, HMDS_B)
    lo, hi = DRAWS[col]
    print(f'  {col:20s} draws {lo:2d}-{hi:2d}  {a} + {b} * u : {tally[col][0]} of {tally[col][1]} cells reproduced')
print('Not reproduced (listed in the README under "Not explained"):')
for col, row in sorted(NOT_REPRODUCED):
    k = row - 1
    print(f'  {col} row {row}: published {rows[k][col]}, generated {GENERATED[col][k]:.3f}')
for msg in unexpected:
    print('MISMATCH', msg)
ok = sum(t[0] for t in tally.values())
n = sum(t[1] for t in tally.values())
print(f'{ok} of {n} claimed cells reproduced exactly at the printed precision '
      f'(10 further cells of these columns not reproduced).')
sys.exit(0 if ok == n and not unexpected else 1)
