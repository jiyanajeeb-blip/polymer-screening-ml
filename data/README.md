# Input data

The input datasets are not redistributed in this repository. Download them from the original sources below and place the files in this folder with the file names shown before running the notebooks.

| File name expected here | Dataset | Source |
|---|---|---|
| `Egc.txt`, `Egb.txt`, `Ei.txt`, `Eea.txt` | DFT polymer properties (chain band gap, bulk band gap, ionization energy, electron affinity) | Khazana polymer database: https://khazana.gatech.edu/ — Kuenneth *et al.*, *Patterns* **2**, 100238 (2021), https://doi.org/10.1016/j.patter.2021.100238 |
| `HOPV15.csv` | Harvard Organic Photovoltaic Dataset (HOPV15) | Figshare: https://figshare.com/articles/HOPV15_Dataset/1610063/4 — Lopez *et al.*, *Sci. Data* **3**, 160086 (2016), https://doi.org/10.1038/sdata.2016.86 |
| `20k_polymers.csv`, `Polymers_SA_less_than_6.csv` | Generated library of 20,000 polymers and the subset with synthetic accessibility score below 6 | Alomayrah *et al.*, *ChemistrySelect* **11**, e73595 (2026), https://chemistry-europe.onlinelibrary.wiley.com/doi/10.1002/slct.73595 |

The Phase 1 and Phase 4 notebooks check that these files are present and report any that are missing.
