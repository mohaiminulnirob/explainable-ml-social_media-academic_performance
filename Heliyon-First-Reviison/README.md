# Revision implementation and reproducibility package

This package contains the reporting implementation of the reusable machine-learning and explainable-AI workflow for four social-media/academic-outcome tasks and a supplementary synthetic student-habits application. Its contribution combines configurable, training-fitted processing, repeated nested model selection, class-sensitive evaluation, paired model comparisons and checked attribution grouped into original variables.

## Contents

- `notebooks/dataset1.ipynb` through `dataset5.ipynb`: complete executable implementations. Code cells are unchanged from the reporting notebooks; saved outputs and execution metadata are removed.
- `run_analysis.py`: command-line execution of those same code cells with explicit input/output paths.
- `environments/`: exact direct package versions recorded separately for each reporting run. The full recorded environment is also retained under `evidence/datasetN/environment_freeze.txt`.
- `evidence/datasetN/`: configurations, final selections, candidate search results, repeated nested metrics, holdout aggregate metrics, paired comparisons, class reports and grouped SHAP summaries.
- `publication/`: available figure assets and full-precision supplementary table CSVs, plus Dataset 5 presentation exports.
- `docs/DATA_SOURCES.md`: dataset retrieval, identification and reuse information.
- `docs/IMPLEMENTATION.md`: execution procedure and methodological mapping.
- `REPORTING_MANIFEST.json`, `SHA256SUMS.json` and `verify_package.py`: reporting identities, input hashes and package integrity checks.

## Execute

Use the Python version recorded in the relevant manifest (the reporting runs record Python 3.11.16). Create a dedicated environment and install the recorded requirements, plus Jupyter if using notebooks. These are recorded versions, not a newly tested dependency resolution on every operating system.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r environments/dataset1-requirements.txt
.\.venv\Scripts\python.exe run_analysis.py --dataset 1 --data "C:\data\Social_Media_Impact_OnStudents.csv" --output "C:\analysis\revision-reproduction"
```

For another dataset, use its requirements file and dataset number. Obtain the exact input file described in `docs/DATA_SOURCES.md`; compare its SHA256 with `REPORTING_MANIFEST.json`. Dataset 4's exact reporting input is included as `data/dataset4.csv`. Obtain the other four inputs from the cited sources.

```powershell
python verify_package.py --input 4 data/dataset4.csv
python run_analysis.py --dataset 4 --data data/dataset4.csv --output reproduction_outputs
```

The default command executes the full workflow, including tuning, nested evaluation, supplementary estimators, diagnostics and SHAP. It can require substantial compute time. `--smoke` checks execution with reduced settings and cannot reproduce the reported results. Alternatively, open the appropriate notebook, set `DATA_PATH` and `CONFIG['output_root']` in its first cell, disable automatic dependency installation after installing the recorded requirements, then run all cells in order.

```powershell
python verify_package.py
python verify_package.py --input 1 "C:\data\Social_Media_Impact_OnStudents.csv"
```

Fresh outputs must be written separately from `evidence/`. Explicit output paths and display/dependency-install overrides alter the run signature, so new directory identifiers can differ from the frozen identifiers even with unchanged scientific settings. Compare settings and aggregate metrics rather than expecting identical directory names, runtime values or binary artifacts. Library/platform differences and numerical approximations can also affect results.

## Reporting scope

| Dataset | Frozen run | Selected single model |
| --- | --- | --- |
| 1 | `dataset1_row_full_73f7cbda4343` | KNN |
| 2 | `dataset2_row_full_48f304a94e90` | KNN |
| 3 | `dataset3_row_full_4f7f6a610504` | AdaBoost |
| 4 | `dataset4_row_full_f8250abac55e` | Random Forest |
| 5 | `dataset5_row_full_ea70b79a733a` | Linear Regression |

Dataset 3 uses the restored unweighted implementation; its disclosed development history is retained in `docs/DEVELOPMENT_HISTORY.md`. Dataset 5 is a configuration-reuse example, not independent population validation. Optional CNN/LSTM code remains available for future suitably represented temporal applications; these components were not executed in the reporting runs.

`evidence/` contains selected aggregate reporting artifacts, not resume checkpoints. A fresh run regenerates local predictions, split membership, model checkpoints and explanations. The author-authorized Dataset 4 input is included separately under `data/`. Other raw inputs, row-level analysis outputs, fitted model binaries, reviewer correspondence, manuscript drafts and internal Prism instructions are excluded from the upload package.

Package verification checks code preservation, integrity and saved headline metrics. It does not constitute a new training run or independent reproduction. The original source files and reporting results were preserved during assembly. Repository updates should retain the earlier submission history and identify this package as the revision implementation; the original baseline should not be relabeled as these results.

No new software licence is granted by this package. Dataset licences remain separate from any repository software licence. After upload, create a versioned GitHub release and cite the release or an archived DOI in the manuscript's code-availability statement, using the actual published identifier.
