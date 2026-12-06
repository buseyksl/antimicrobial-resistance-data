# AMR Data (WHO Summary)

Exploratory analysis of `amr_data.csv` (57 rows, 16 columns) with `pandas` and `matplotlib`.

## Files

- `amr_data.csv`: WHO summary data
- `inspect_data.py`: checks shape, columns, and sample rows
- `analysis.py`: cleans numeric columns, prints top resistance and 2018–2023 annual change rows, saves 4 charts to `figures/`
- `figures/`: 4 generated charts (pathogen, region, heatmap, 2018–2023 trend)

## Findings

Highest `resistance_pct` rows:
- *Acinetobacter spp.* / Imipenem (Eastern Mediterranean): 85.0%
- *Neisseria gonorrhoeae* / Ciprofloxacin (Global): 75.0%
- *Klebsiella pneumoniae* / Cefotaxime (Africa): 70.0%
- *Escherichia coli* / Ceftriaxone (Africa): 70.0%
- *Acinetobacter spp.* / Imipenem (Africa): 65.0%

2018–2023 annual change (`trend_2018_2023_annual_pct_change`), 1 row per pathogen here:
- *Acinetobacter spp.*: +5.3%/yr
- *Escherichia coli*: +1.3%/yr
- *Staphylococcus aureus (MRSA)*: -2.5%/yr
- *Neisseria gonorrhoeae*: -3.2%/yr
- *Streptococcus pneumoniae*: -11.0%/yr

## Notes

- Summary table (57 rows), not raw isolate data.
- Only 1 trend row per pathogen in this file, so treat these as single-record figures rather than a broad average.
- `countries_reporting` and confidence intervals (`resistance_pct_lower_ci`, `resistance_pct_upper_ci`) vary by row.

## Run

```bash
pip install pandas matplotlib
python inspect_data.py
python analysis.py
