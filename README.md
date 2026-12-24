# Reproducing data in "Replacing critical point drying with hexamethyldisilazane drying enhances the ultrastructural preservation of cell surface projections in the parasite Trichomonas vaginalis for scanning electron microscopy" with a random number generator

**Summary**

- S1 Dataset, Table A ("Values used to build Fig 1D") lists 50 per-parasite surface areas (µm²) for each drying method (CPD, HMDS) in each of three experiments. In the 2nd- and 3rd-experiment columns, 190 of the 200 cells equal NumPy's legacy generator seeded with 42, drawn 100 times, at the printed three decimals.
- The recipe is `CPD = 20.45907 + 60.567 u` and `HMDS = 14.13374 + 90.198 u`. Draws 0–49 give the 2nd experiment and draws 50–99 the 3rd. CPD and HMDS of the same experiment use the same draws, so every HMDS value is a fixed linear function of the CPD value in its row.
- The paper presents these values as ImageJ measurements of "at least 50 randomly selected parasites per sample". It does not say that any value was simulated.
- The reported results "56.7 ± 23.4 µm²" (HMDS) and "48.9 ± 16.7 µm²" (CPD) and the bars of Fig 1D match the pooled 150 values per group (56.75 ± 23.39 and 48.94 ± 16.69), which include the reproduced columns. The pooled mean equals the 1st experiment's mean to within 0.001 µm² for both methods.
- The 1st-experiment columns are not reproduced by any generator in the screen's index.

## Paper

Tuanne dos Santos Melo, Abigail Miranda-Magalhães, Regina Celia Bressan Queiroz de Figueiredo, Antonio Pereira-Neves. "Replacing critical point drying with hexamethyldisilazane drying enhances the ultrastructural preservation of cell surface projections in the parasite Trichomonas vaginalis for scanning electron microscopy." *PLOS One* 20(10): e0333745 (2025). DOI: [10.1371/journal.pone.0333745](https://doi.org/10.1371/journal.pone.0333745). Europe PMC: [PMC12500116](https://europepmc.org/article/PMC/PMC12500116).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## How to reproduce

1. **Find the published values.** Download S1 Dataset (`pone.0333745.s009.docx`) from the article's Supporting information at <https://doi.org/10.1371/journal.pone.0333745>. It is also in the PMC Open Access bucket: <https://pmc-oa-opendata.s3.amazonaws.com/PMC12500116.1/pone.0333745.s009.docx>. Open the first table, "Table A. Values used to build Fig 1D". It has six columns of 50 surface areas: 1st, 2nd and 3rd experiment, each with CPD and HMDS. The reproduced values are the 2nd experiment CPD and HMDS columns and the 3rd experiment CPD and HMDS columns, table rows 1–50 below the three header rows. `surface_areas.csv` in this repository is a transcription of all six columns, cell text as printed, including decimal commas such as `68,015`.
2. **Get the code.**
   ```
   git clone https://github.com/Metascience-Observatory-Reproductions/PLOS-One-2025-PMC12500116-10.1371--journal.pone.0333745-trichomonas-surface-areas.git
   cd PLOS-One-2025-PMC12500116-10.1371--journal.pone.0333745-trichomonas-surface-areas
   ```
3. **Install.** You need Python 3. The replay uses NumPy's legacy `RandomState`, whose stream has not changed between NumPy versions.
   ```
   pip install -r requirements.txt
   ```
4. **Run the replay.**
   ```
   python replay.py
   ```
   It prints:
   ```
   S1 Dataset, Table A (values behind Fig 1D): NumPy RandomState(42), random_sample()
     2nd experiment CPD   draws  0-49  20.45907 + 60.567 * u : 49 of 49 cells reproduced
     2nd experiment HMDS  draws  0-49  14.13374 + 90.198 * u : 45 of 45 cells reproduced
     3rd experiment CPD   draws 50-99  20.45907 + 60.567 * u : 50 of 50 cells reproduced
     3rd experiment HMDS  draws 50-99  14.13374 + 90.198 * u : 46 of 46 cells reproduced
   Not reproduced (listed in the README under "Not explained"):
     2nd experiment CPD row 9: published 56.860, generated 56.867
     2nd experiment HMDS row 7: published 20.123, generated 19.373
     2nd experiment HMDS row 11: published 20.123, generated 15.990
     2nd experiment HMDS row 30: published 20.123, generated 18.323
     2nd experiment HMDS row 33: published 20.128, generated 20.001
     2nd experiment HMDS row 43: published 20.126, generated 17.236
     3rd experiment HMDS row 9: published 20.124, generated 18.213
     3rd experiment HMDS row 23: published 20.125, generated 14.632
     3rd experiment HMDS row 34: published 20.123, generated 19.867
     3rd experiment HMDS row 49: published 20.127, generated 16.426
   190 of 190 claimed cells reproduced exactly at the printed precision (10 further cells of these columns not reproduced).
   ```
   Success is the last line `190 of 190 ...` with exit status 0. The script fails if any other cell differs, or if one of the ten listed cells starts to match. It writes `compare.csv`, with the published value, the exact generated value and the difference for every cell of the four columns.
5. **Check it by hand, without this repository's code.** In a plain Python session:
   ```python
   import numpy as np
   np.random.seed(42)
   u = np.random.rand(100)
   print([float(round(20.45907 + 60.567 * x, 3)) for x in u[0:3]])    # 2nd experiment CPD, rows 1-3
   print([float(round(14.13374 + 90.198 * x, 3)) for x in u[0:3]])    # 2nd experiment HMDS, rows 1-3
   print([float(round(20.45907 + 60.567 * x, 3)) for x in u[50:53]])  # 3rd experiment CPD, rows 1-3
   ```
   prints
   ```
   [43.144, 78.041, 64.794]
   [47.917, 99.886, 80.158]
   [79.184, 67.407, 77.362]
   ```
   These are Table A's printed cells: 2nd experiment CPD rows 1–3 (43.144, 78.041, 64.794), 2nd experiment HMDS rows 1–3 (47.917, 99.886, 80.158) and 3rd experiment CPD rows 1–3 (79.184, 67.407, 77.362).

## Dataset

S1 Dataset is a Word file. Its caption in the article reads: "The values behind the means, standard deviations and other measures reported, as well the values used to build the graphs." Its first table is headed "Table A. Values used to build Fig 1D", with the column header "Surface area of parasites (µm2)".

What the paper says the values are:

- Materials and methods, *Quantitative and statistical analysis*: "All results represent the mean of three independent experiments; each performed at least in duplicate. Surface area measurements of CPD- and HMDS-dried parasites were obtained from SEM images of at least 50 randomly selected parasites per sample using ImageJ software (https://imagej.nih.gov/ij/download.html), employing the “area” parameter."
- Fig 1 legend, panel D: "Bars represent the mean ± standard deviation from three independent experiments. SEM images of 50 randomly selected parasites per sample were analyzed using ImageJ software (area parameter). Individual points represent the measured surface area of each parasite. HMDS-dried parasites exhibit a significantly larger surface area compared to CPD-dried parasites. **p < 0.01, Mann–Whitney U test."
- Results and discussion: "HMDS-dried parasites showed significantly larger mean surface area (56.7 ± 23.4 µm²) compared to those dried using CPD (48.9 ± 16.7 µm²) ( Fig 1D )."
- Data Availability: "All relevant data are within the manuscript and its Supporting information files."

The XML was searched for simulat, synthetic, seed, hypothetical, illustrat, example and random. Every use of "random" describes "randomly selected" parasites or projections. Nothing says that any surface area was generated.

## Finding

```python
import numpy as np

# One seed, then 100 uniform draws on [0, 1)
np.random.seed(42)
u = np.random.rand(100)

# Constants of the two maps
CPD_LOW = 20.45907
CPD_WIDTH = 60.567
HMDS_LOW = 14.13374
HMDS_WIDTH = 90.198

# 2nd experiment: draws 0-49, one row per draw; CPD and HMDS use the same draw
cpd_2nd = []
hmds_2nd = []
for i in range(50):
    cpd_2nd.append(round(CPD_LOW + CPD_WIDTH * u[i], 3))
    hmds_2nd.append(round(HMDS_LOW + HMDS_WIDTH * u[i], 3))

# 3rd experiment: draws 50-99, one row per draw; CPD and HMDS use the same draw
cpd_3rd = []
hmds_3rd = []
for i in range(50):
    cpd_3rd.append(round(CPD_LOW + CPD_WIDTH * u[50 + i], 3))
    hmds_3rd.append(round(HMDS_LOW + HMDS_WIDTH * u[50 + i], 3))

# Nine HMDS values come out below 20.123 (2nd experiment rows 7, 11, 30, 33, 43;
# 3rd experiment rows 9, 23, 34, 49). Table A prints 20.123-20.128 in those cells.

# Table A, rows 1-50: 2nd experiment CPD, HMDS, 3rd experiment CPD, HMDS
for row in range(50):
    print(row + 1, cpd_2nd[row], hmds_2nd[row], cpd_3rd[row], hmds_3rd[row])
```

- **Distribution.** Uniform. CPD covers [20.459, 81.026) and HMDS covers [14.134, 104.332), rounded to three decimals. Other constants close to these also reproduce the cells; these are the roundest that reproduce all 190.
- **Stream positions.** One seed and 100 consecutive draws. Draws 0–49 fill rows 1–50 of the 2nd experiment and draws 50–99 fill rows 1–50 of the 3rd experiment. Each draw makes both the CPD and the HMDS value of its row.
- **Derived values.** HMDS = −16.334 + 1.48923 × CPD, within 0.01, in every reproduced row of the 2nd and 3rd experiments (`checks.py`, observation 4). There are no other derived columns in Table A.
- **Not reproduced.** The nine HMDS cells printed as 20.123–20.128 are exactly the cells where the recipe gives a value below 20.123 (14.632–20.001). The 2nd experiment CPD row 9 is printed 56.860, and the recipe gives 56.867. See "Not explained".
- The paper does not say that any of these values were simulated.

To run and check it, see "How to reproduce".

## Published vs generated values

Table A as printed (decimal commas kept) and the generated value at the printed number of decimals. Generated values in **bold** differ from the printed cell. The full comparison is in `compare.csv`.

<table>
<tr><th rowspan="2">row</th><th colspan="2">2nd experiment CPD</th><th colspan="2">2nd experiment HMDS</th><th colspan="2">3rd experiment CPD</th><th colspan="2">3rd experiment HMDS</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>1</td><td>43.144</td><td>43.144</td><td>47.917</td><td>47.917</td><td>79.184</td><td>79.184</td><td>101.588</td><td>101.588</td></tr>
<tr><td>2</td><td>78.041</td><td>78.041</td><td>99.886</td><td>99.886</td><td>67.407</td><td>67.407</td><td>84.049</td><td>84.049</td></tr>
<tr><td>3</td><td>64.794</td><td>64.794</td><td>80.158</td><td>80.158</td><td>77.362</td><td>77.362</td><td>98.875</td><td>98.875</td></tr>
<tr><td>4</td><td>56.718</td><td>56.718</td><td>68.132</td><td>68.132</td><td>74.656</td><td>74.656</td><td>94.845</td><td>94.845</td></tr>
<tr><td>5</td><td>29.909</td><td>29.909</td><td>28.206</td><td>28.206</td><td>56.672</td><td>56.672</td><td>68.063</td><td>68.063</td></tr>
<tr><td>7</td><td>23.977</td><td>23.977</td><td>20.123</td><td><b>19.373</b></td><td>25.819</td><td>25.819</td><td>22.116</td><td>22.116</td></tr>
<tr><td>9</td><td>56.860</td><td><b>56.867</b></td><td>68.353</td><td>68.353</td><td>23.198</td><td>23.198</td><td>20.124</td><td><b>18.213</b></td></tr>
<tr><td>11</td><td>21.706</td><td>21.706</td><td>20.123</td><td><b>15.990</b></td><td>44.000</td><td>44.000</td><td>49.192</td><td>49.192</td></tr>
<tr><td colspan="9">rows 6, 8, 10 and 12-45: see <code>compare.csv</code></td></tr>
<tr><td>46</td><td>60.586</td><td>60.586</td><td>73.892</td><td>73.892</td><td>50.367</td><td>50.367</td><td>58.673</td><td>58.673</td></tr>
<tr><td>47</td><td>39.338</td><td>39.338</td><td>42.249</td><td>42.249</td><td>52.119</td><td>52.119</td><td>61.283</td><td>61.283</td></tr>
<tr><td>48</td><td>51.958</td><td>51.958</td><td>61.043</td><td>61.043</td><td>46.354</td><td>46.354</td><td>52.697</td><td>52.697</td></tr>
<tr><td>49</td><td>53.572</td><td>53.572</td><td>63.446</td><td>63.446</td><td>21.999</td><td>21.999</td><td>20.127</td><td><b>16.426</b></td></tr>
<tr><td>50</td><td>31.655</td><td>31.655</td><td>30.807</td><td>30.807</td><td>26.994</td><td>26.994</td><td>23.865</td><td>23.865</td></tr>
</table>

## Figure 1 compared with the S1 Dataset

Fig 1D is a raster image: two bars (mean) with SD error bars, and one dot per parasite. The y axis is calibrated from the figure's own ticks at 0 and 100 (accuracy about ±0.2 µm²). The bar tops and error-bar caps are read off the image by `make_overlays.py` and compared with the statistics recomputed from all 150 Table A values of each group (`figure_comparison.csv`). The bar tops below are read at the upper edge of each bar's black outline; read at the centre of the outline they are 48.69 (CPD) and 56.46 (HMDS), about two pixels (0.25 and 0.29 µm²) below the recomputed means.

| group | statistic | read from Fig 1D | recomputed from S1 Dataset (n = 150) | difference | reproduced cells among the 150 |
|---|---|---|---|---|---|
| CPD | mean | 48.91 | 48.94 | −0.03 | 99 |
| CPD | mean + SD | 65.67 | 65.63 | +0.05 | 99 |
| CPD | mean − SD | 32.22 | 32.25 | −0.03 | 99 |
| HMDS | mean | 56.60 | 56.75 | −0.15 | 91 |
| HMDS | mean + SD | 80.12 | 80.14 | −0.03 | 91 |
| HMDS | mean − SD | 33.31 | 33.36 | −0.05 | 91 |

- **CPD:** both caps agree with the pooled 150 values (48.94 ± 16.69) within 0.05 µm², and the bar within 0.3 µm² (about two pixels).
- **HMDS:** both caps agree with the pooled 150 values (56.75 ± 23.39) within 0.05 µm², and the bar within 0.3 µm² (about two pixels). The figure's bottom row of HMDS dots sits at about 20 µm², the level of the nine cells printed as 20.123–20.128.
- The six statistics are those of the pooled 150 values, not of the 1st experiment alone (CPD 48.94 ± 13.83, HMDS 56.75 ± 15.56; `checks.py`, observation 1). The individual dots were not matched one by one, because their horizontal spread is layout.

## Figure overlays

Red dashes are Table A values that `replay.py` reproduces and light-blue dashes are the other Table A values of the group (1st experiment and the ten cells not reproduced), each drawn at its height across half of the bar. The orange circle and caps are the mean ± SD recomputed from the file.

![Fig. 1D: published, and with the S1 Dataset values drawn on top](overlays/figure_1D_overlay.png)

Fig. 1D of dos Santos Melo et al. 2025 (CC BY 4.0), with the S1 Dataset values drawn on top.

## Supporting observations (`python checks.py`)

1. **Reported statistics.** Pooled over the three experiments, CPD = 48.94 ± 16.69 and HMDS = 56.75 ± 23.39 (n = 150 each), against "48.9 ± 16.7 µm²" and "56.7 ± 23.4 µm²" in the Results. The 1st experiment alone gives the same means with smaller SDs (13.83 and 15.56).
2. **Means of the generated columns.** The mean of the 100 reproduced CPD values is 48.93650 and the 1st experiment's CPD mean is 48.93716 (difference −0.00066). For HMDS the figures are 56.75372 and 56.75426 (−0.00054).
3. **Mann–Whitney U test** (Fig 1D legend: "**p < 0.01"). Pooled 150 vs 150: U = 13328, two-sided p = 0.0057. Each experiment alone gives p = 0.0034 (1st), 0.28 (2nd) and 0.12 (3rd).
4. **Shared draws.** In the 2nd and 3rd experiments the rank correlation of CPD and HMDS across rows is 1.0000. HMDS = −16.334 + 1.48923 × CPD, with a largest residual of 0.0099 (2nd) and 0.0010 (3rd), and 90.198 / 60.567 = 1.48923. In the 1st experiment the rank correlation is 0.3937.
5. **Low HMDS cells.** Nine HMDS cells (five in the 2nd experiment, four in the 3rd) are printed as 20.123–20.128. The next-smallest HMDS values are 22.944 (2nd) and 20.812 (3rd), and the 1st-experiment minimum is 21.459.
6. **Printing.** The 1st experiment CPD column has decimal commas in rows 26–33. The 2nd experiment has one in CPD row 26 and one in HMDS row 42. One cell, 2nd experiment HMDS row 36, has two decimals (`87.05`). The comma cells in the 2nd experiment reproduce when the comma is read as a decimal point.
7. **Ranges.** The reproduced CPD columns span 20.794–80.232 and the 1st experiment CPD spans 22.987–91.600. The CPD map covers [20.459, 81.026).
8. **Fig 1D** agrees with the pooled statistics (table above).
9. **Other columns screened again** (saved in `screen/`). With decimal commas read as points, the six Table A columns match only in the four columns above. The 150 cytoneme lengths of Table C (read row-wise and column-wise) and the rows of Tables B, D, E and F have no match.

## Not explained

- **Nine HMDS cells printed as 20.123–20.128** (2nd experiment rows 7, 11, 30, 33, 43; 3rd experiment rows 9, 23, 34, 49). The recipe gives 14.632–20.001 for these cells, and they are the only HMDS cells where it gives less than 20.123. The rule that produced 20.123–20.128 was not found.
- **2nd experiment CPD row 9**, printed 56.860; the recipe gives 56.8668 (56.867 at three decimals). All 49 other cells of the column reproduce.
- **The 1st experiment columns** (CPD and HMDS, 100 cells) are not reproduced. The original screen and the re-screen in `screen/` found no generator in the index for them.
- **The constants** 20.45907, 60.567, 14.13374 and 90.198 are not round numbers. How they were chosen is not known. Observation 2 shows that the reproduced values have, to within 0.001, the 1st experiment's mean.
- Tables B, D, E and F of S1 Dataset (percentages, 12 values per row) and the 150 cytoneme lengths of Table C have no match in the re-screen (`screen/`, observation 9).

## Open checks

- An earlier version of this work (for example a dissertation by the first author in the Fiocruz repository ARCA) was not found. The repository's search could not be reached from this machine.
- The first-round response to reviewers is not in the article's files. In the first-round decision letter (peer-review history in the article XML), Reviewer #2 wrote: "The authors are advised to increase the sample size (consider different species and strains of Trichomonas) and repeat the experiments to ensure more robust and generalizable results." The second-round response (`pone.0333745.s012.docx`) does not discuss the surface-area data. Whether the 2nd and 3rd experiments were added in revision is not known.
- The rule behind the nine HMDS cells at 20.123–20.128 is not known.

## Status

- Found with `rngdetect` version 0.6.1 (PMC Open Access supplementary-spreadsheet screen, 2026-12-20).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match. It does not establish how or why the values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

## Technical notes

- A cell counts as reproduced when Python's `round(generated, d)` equals the printed value, where d is the number of printed decimals (three, or two for `87.05`).
- The screen's replay kit fitted the 2nd experiment HMDS column with the nine low cells included, so its map for that column (block F1B3, `15.783 + 87.109 u`) reproduces none of the cells, and the kit's own `replay.py` reports 144 of 190 and exits non-zero. Fitted without the nine low cells, the column has the same map as the 3rd experiment HMDS column, and this repository's `replay.py` reproduces 45 of its 45 other cells.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | pone.0333745.s009.docx (S1 Dataset), Table A, column 3rd experiment CPD | `np.random.seed(42)`, then `20.4591 + 60.567 * np.random.random_sample(100)` | `rng(42)`, then `20.4591 + 60.567 * rand(100, 1)` | 50–99 | 50 of 50 |
| F1B2 | pone.0333745.s009.docx (S1 Dataset), Table A, column 2nd experiment CPD | `np.random.seed(42)`, then `20.4595 + 60.5672 * np.random.random_sample(50)` | `rng(42)`, then `20.4595 + 60.5672 * rand(50, 1)` | 0–49 | 49 of 49 |
| F1B3 | pone.0333745.s009.docx (S1 Dataset), Table A, column 2nd experiment HMDS | `np.random.seed(42)`, then `15.783188191878054 + 87.10864979296278 * np.random.random_sample(50)` | `rng(42)`, then `15.783188191878054 + 87.10864979296278 * rand(50, 1)` | 0–49 | 0 of 46 |
| F1B4 | pone.0333745.s009.docx (S1 Dataset), Table A, column 3rd experiment HMDS | `np.random.seed(42)`, then `14.1337 + 90.1981 * np.random.random_sample(98)` | `rng(42)`, then `14.1337 + 90.1981 * rand(98, 1)` | 73–97 | 24 of 24 |
| F1B5 | pone.0333745.s009.docx (S1 Dataset), Table A, column 3rd experiment HMDS | `np.random.seed(42)`, then `14.1337 + 90.1981 * np.random.random_sample(72)` | `rng(42)`, then `14.1337 + 90.1981 * rand(72, 1)` | 59–71 | 13 of 13 |
| F1B6 | pone.0333745.s009.docx (S1 Dataset), Table A, column 3rd experiment HMDS | `np.random.seed(42)`, then `14.134 + 90.1976 * np.random.random_sample(58)` | `rng(42)`, then `14.134 + 90.1976 * rand(58, 1)` | 50–57 | 8 of 8 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **MATLAB.** `rng(seed); rand` gives the same stream as NumPy's `RandomState(seed).random_sample`;
  `rng('default')` is seed 5489. `replay.m` runs in MATLAB and in GNU Octave (Octave loads the
  MT19937 state file).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `surface_areas.csv` | S1 Dataset Table A, all six columns, cell text as printed |
| `cytoneme_lengths.csv` | S1 Dataset Table C, 150 cytoneme lengths (screened, no match) |
| `replay.py` | regenerates the four columns with NumPy, compares every cell, writes `compare.csv` |
| `compare.csv` | row, draw numbers, then published, generated and diff for each of the four columns |
| `checks.py` | recomputed statistics, Mann–Whitney tests, shared draws, printing, screen results |
| `make_overlays.py` | Fig 1D calibration, bar and cap readings, overlay image |
| `figure_comparison.csv` | bar and error-bar values read from Fig 1D vs recomputed from the file |
| `overlays/figure_1D_overlay.png` | Fig 1D as published and with the file's values drawn on top |
| `screen/` | `rngdetect` re-screen inputs and outputs (Table A with decimal commas fixed; Table C; Tables B, D, E, F) |
| `requirements.txt` | Python packages |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
python make_overlays.py   # needs sources/10.1371--journal.pone.0333745.pdf (the article PDF)
cd rngdetect_replay_kit; python replay.py; octave --no-gui --quiet replay.m   # 144 of 190; see Technical notes
```

**Funding stated** (Funding). "This research was supported with grant from Fiocruz PROEP-IAM IAM-005-FIO-22-2-13 and Coordenação de Aperfeiçoamento de Pessoal de Nível Superior - Brasil (CAPES) - Finance Code 001. TSM and AMM are PhD fellow from Coordenação de Aperfeiçoamento de Pessoal de Nível Superior (CAPES). The funders had no role in study design, data collection and analysis, decision to publish, or preparation of the manuscript."
