# Re-evaluating Multi-View Intrusion Detection for IoT

Code and results for the article:

> A. Er-Rahmani, M. El Ghmary and H. Echoukairi, “Re-evaluating Multi-View Intrusion Detection for IoT: Temporal Leakage, Label Quality and Fusion Design,” submitted to *Internet of Things: Engineering Cyber Physical Human Systems* (Elsevier), 2026.

The repository contains the pipelines that build time-aligned network, host and context views from **TON_IoT** and **X-IIoTID**, the evaluation protocols (session-blocked, coverage-controlled, leakage-controlled, within-class temporal and global chronological splits), the context-gated detector CAMID and eleven baselines, the statistical analysis and the edge benchmark. It also contains every result table from which the numbers in the article are taken.

The datasets themselves are **not** redistributed; download them from their maintainers (see *Data*).

## Repository structure

```
notebooks/
  ton_iot/
    01_P1_all_window_session_blocked.ipynb      P1 (Table 5, first column)
    02_P2_coverage_controlled.ipynb             P2 (Table 5) and label-ambiguity analysis (Fig. 6)
    03_P3_label_informed_alignment.ipynb        P3 with the label-informed +7 h IoT offset (sensitivity)
    04_P3_recorded_clock_reference_main.ipynb   P3 main setting: label-free calibration, recorded-clock reference,
                                                main comparison, TOST, ablations, missing views, edge benchmark
  x_iiotid/
    01_within_class_splits.ipynb                random / within-class blocked / within-class forward splits
    02_global_chronological_split.ipynb         global chronological split (Section 5.4), TOST, edge benchmark
results/
  ton_iot/<protocol>/                           tables/ (CSV, LaTeX, Markdown), figures/, RESULTS_SUMMARY.md,
  x_iiotid/<setting>/                           config_and_environment.json (all hyperparameters, seeds, versions)
  T7b_corrected_resampled_TOST.csv              corrected resampled t-tests and equivalence tests (Table 7)
analysis/
  corrected_equivalence_tests.py                recomputes T7b from the T5 tables
  make_paper_figures.py                         redraws the article's figures from results/
  make_global_split_figure.py                   redraws Fig. 10 and Fig. 2
requirements.txt
```

## Mapping from the article to the files

| Article | File |
|---|---|
| Table 5 (P1, P2, P3 under both alignments) | `results/ton_iot/*/tables/T4_*`, `T15_leakage_and_validity_controls` |
| Tables 6, 9 (main comparison, additional metrics) | `results/ton_iot/P3_recorded_clock_reference_main/tables/T4_*`, `results/x_iiotid/global_chronological_split/tables/T4_*` |
| Table 7 (paired tests, equivalence) | `T5_*`, `T5b_*` and `results/T7b_corrected_resampled_TOST.csv` |
| Table 8 (class support) | `T3_split_class_counts_per_run` (TON_IoT), `X3_split_class_counts` (X-IIoTID) |
| Table 10 (ablations) | `T10_ablations`, `T13_window_length_ablation` |
| Table 11 (view × split) | `X4_view_by_split_grid_gradient_boosting`, `X5_neural_models_by_split` |
| Tables 12–13, Fig. 10 (global split) | `XG1_*`, `XG2_*`, `XG2b_*`, `XG3_*` |
| Fig. 11 (missing views) | `T11_RQ2_missing_modality_macroF1` |
| Table 14, Fig. 12 (edge) | `T16_*`, `T16b_edge_mean_sd_over_runs`, `cpu_info.txt` |
| Fig. 2 (clock calibration) | `S1_sources_records_and_clock_offsets`, `figures/S1_clock_offset_calibration.png` |

## Data

* **TON_IoT** (UNSW Canberra): download the *Processed* datasets (network, Linux, Windows, IoT) and the *SecurityEvents_GroundTruth* files, and zip them as `TON_IoT_Processed_GroundTruth.zip` in the working folder of the notebooks.
* **X-IIoTID**: download `X-IIoTID dataset.csv` from the authors’ release and zip it as `X-IIoTID_dataset_csv.zip`.

The notebooks unzip the archives, stream the sources in chunks and cache intermediate results in `*_work*/` folders.

## How to reproduce

Tested on Ubuntu with Python 3.14.4, PyTorch 2.11.0 (CUDA 12.8), an NVIDIA RTX PRO 6000 Blackwell GPU and 32 GB of RAM.

```bash
python -m venv .venv && source .venv/bin/activate
pip install torch==2.11.0 --index-url https://download.pytorch.org/whl/cu128
pip install -r requirements.txt
jupyter lab
```

Run the notebooks in numerical order within each dataset. The later TON_IoT notebooks reuse the binned sources cached by notebook 01 (`REUSE_FROM = 'camid_work'`). The X-IIoTID notebook 02 reuses the trained models of notebook 01.

Notebook `04` selects the clock alignment through the environment variable `CAMID_OFFSET_MODE`:

| Value | Meaning |
|---|---|
| `label_free` (default; main setting) | label-free activity-correlation calibration; sources without a significant signal keep their recorded clocks |
| `label_based` | offsets that maximise the overlap of attack-labelled minutes (IoT: +7 h); sensitivity analysis |
| `none` | all recorded clocks |

Each notebook writes its tables (CSV, LaTeX, Markdown and one Excel workbook), figures (PNG and PDF), a `RESULTS_SUMMARY.md` and a `config_and_environment.json` file. The JSON file contains every hyperparameter, seed and package version.

To recompute the corrected equivalence tests and redraw the figures from the stored results, run from the repository root:

```bash
python analysis/corrected_equivalence_tests.py
python analysis/make_paper_figures.py           # set XIIOTID_CSV=/path/to/X-IIoTID\ dataset.csv for Fig. 4
python analysis/make_global_split_figure.py
```

## Key settings

* **Windows (TON_IoT):** 30 s (6 bins of 5 s). Labels follow source votes (≥ 2 records and ≥ 2% of the window; ground truth ≥ 1 event). P3 uses network labels only, guard sources and a 4-window purge.
* **Splits:**
  * TON_IoT: session-blocked 70/15/15 over five seeds, with test sets overlapping across runs.
  * X-IIoTID within-class: 10 blocks per class, 5 folds and a 60-s purge.
  * X-IIoTID global: cut-offs at the 0.6, 0.7 and 0.8 time quantiles with a 60-s purge.
* **Models:**
  * Neural models: d = 128, 4 heads, AdamW (lr 1e-3, weight decay 1e-4), one-cycle schedule, modality dropout 0.2.
  * Random forest: 200 trees, max_features = sqrt, min_samples_leaf = 2, max_samples = 0.5, balanced_subsample.
  * Histogram gradient boosting: 300 iterations, learning rate 0.1, balanced class weights.
* **Statistics:**
  * Five runs (three for ablations).
  * Paired t-test with Holm correction.
  * TOST with the Nadeau–Bengio corrected variance; primary margin ±0.02 macro-F1.

## Licence

Code: MIT (see `LICENSE`). Result tables and figures: CC BY 4.0. The datasets remain under the licences of their maintainers.

## Citation

See `CITATION.cff`. Please cite the article and the TON_IoT and X-IIoTID papers when using this code.
