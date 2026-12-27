# Machine-Learning Screening of Conducting Polymers for ZnO/TiO₂ Hybrid Photodetectors

This repository holds the code, data and results for an uncertainty-aware machine-learning workflow. The workflow predicts the chain band gap (E<sub>gc</sub>), ionization energy (E<sub>i</sub>) and electron affinity (E<sub>ea</sub>) of conjugated polymers and screens a candidate library for band-edge alignment with ZnO and TiO₂.

## Repository layout

```
polymer-screening-ml/
├── notebooks/        Jupyter notebooks, one per analysis phase (run in order)
├── data/             Place the downloaded input datasets here (see data/README.md)
├── phase1/ … phase9/ Outputs written by each notebook (tables, logs, models, plots)
├── figures/          Final manuscript figures (Fig01–Fig19, graphical abstract)
├── polymer_ml.py     Shared helper functions (feature ranking, metrics, CatBoost utilities)
├── requirements.txt
└── LICENSE
```

## Installation

```bash
git clone https://github.com/jiyanajeeb-blip/polymer-screening-ml.git
cd polymer-screening-ml
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
jupyter lab notebooks/
```

The notebooks use paths relative to the repository root (`BASE = ..` from `notebooks/`). Run them from inside `notebooks/`. They also run on Google Colab once the repository is cloned into the session.

## Workflow

Run the notebooks in the order below. Each notebook reads the outputs of the earlier phases and writes to its own folder.

| Order | Notebook | Output folder | Description |
|---|---|---|---|
| 1 | `phase1_data_preparation` | `phase1/` | Curates the DFT datasets: canonical SMILES, removal of conflicting duplicates, Mordred descriptors, and a locked test split. |
| 2 | `phase2_band_gap_models` | `phase2/` | Feature selection by mutual information and CatBoost E<sub>gc</sub> models, compared under repeated cross-validation (Fig. 3a–b). |
| 3 | `phase3_ionization_energy_electron_affinity` | `phase3/` | E<sub>i</sub> and E<sub>ea</sub> models, with predicted E<sub>gc</sub> passed in as a feature (approaches A–C); learning curves (Figs. 2, 3c–d). |
| 4 | `phase4_uncertainty_applicability_domain` | `phase4/` | Conformal prediction intervals, the error-versus-similarity relationship, and the applicability domain of the 20k-polymer library (Figs. 4–6). |
| 5 | `phase5_candidate_screening` | `phase5/` | Builds the candidate library and screens it against ZnO and TiO₂ band edges using pass probabilities (Fig. 7). |
| 6 | `phase5b_structural_filters` | `phase5b/` | Backbone-conjugation and E<sub>i</sub> − E<sub>ea</sub> self-consistency filters; final shortlists (Table S7). |
| 7 | `phase6_model_validation` | `phase6/` | Locked test-set evaluation, SHAP interpretation, and comparison with known polymers (Figs. 12–14). |
| 8 | `phase7_experimental_calibration` | `phase7/` | Correlated uncertainty, band-edge ranges, HOPV15 calibration, g-xTB checks, and polymerization routes (Figs. 8–11, 15). |
| 9 | `phase7f_models_on_measured_data` | `phase7f/` | Models trained directly on measured HOPV15 properties (Fig. 16). |
| 10 | `phase7g_publication_grouped_validation` | `phase7g/` | Cross-validation with folds grouped by publication (Fig. 17d–f). |
| 11 | `phase8_statistical_robustness` | `phase8/` | Harmonised chain ends, grouped learning curves, and re-screening of candidates (Figs. 9, 17a–c; Table 5). |
| 12 | `phase9_extended_resampling_representations` | `phase9/` | Learning curves from 125 resamples, alternative representations (fingerprints, polyBERT), and the robustness forest plot (Figs. 3e–f, 18, 19). |

Phase 9 downloads the polyBERT model from the Hugging Face Hub. Set a `HF_TOKEN` environment variable if you need authenticated access. No token is stored in this repository.

## Data sources

The input datasets are not included in this repository. Download them from the links below and place them in `data/` with the file names listed in [`data/README.md`](data/README.md).

| File | Source |
|---|---|
| `Egc.txt`, `Egb.txt`, `Ei.txt`, `Eea.txt` | Khazana polymer database, https://khazana.gatech.edu/ (Kuenneth *et al.*, *Patterns* **2**, 100238 (2021), https://doi.org/10.1016/j.patter.2021.100238) |
| `HOPV15.csv` | HOPV15 on Figshare, https://figshare.com/articles/HOPV15_Dataset/1610063/4 (Lopez *et al.*, *Sci. Data* **3**, 160086 (2016), https://doi.org/10.1038/sdata.2016.86) |
| `20k_polymers.csv`, `Polymers_SA_less_than_6.csv` | Alomayrah *et al.*, *ChemistrySelect* **11**, e73595 (2026), https://chemistry-europe.onlinelibrary.wiley.com/doi/10.1002/slct.73595 |

## Reproducibility

- Random seeds are fixed (`seed = 42` unless stated otherwise in a notebook).
- Package versions are pinned in `requirements.txt`.
- CatBoost results can differ slightly between CPU architectures.

## Citation

If you use this code or data, please cite:

> [Authors]. Machine-learning screening of conducting polymers for ZnO/TiO₂ hybrid photodetectors. *[Journal]* (2026). DOI: [to be added]

## Licence

The code is released under the MIT Licence (see `LICENSE`). The derived results in `phase1/`–`phase9/` and `figures/` are released under CC BY 4.0. The input datasets are not redistributed; they remain under their original licences.
