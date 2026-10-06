# Input datasets

The implementation reads a local CSV or Excel workbook. Use the first configuration cell or `run_analysis.py --data` to specify its path. Input bytes must match the hashes in `REPORTING_MANIFEST.json` for the frozen reporting inputs; downloading a different repository version can change bytes and results.

| Dataset | Source | Role |
| --- | --- | --- |
| 1 | [Mendeley Data, version 1](https://data.mendeley.com/datasets/zv45t3hx2r/1), DOI `10.17632/zv45t3hx2r.1` | Perceived academic-productivity impact classification |
| 2 | [Figshare](https://doi.org/10.6084/m9.figshare.14905089.v1) | GPA regression |
| 3 | [Mendeley Data, version 3](https://data.mendeley.com/datasets/bbp62xpvpt/3), DOI `10.17632/bbp62xpvpt.3` | AP composite classification |
| 4 | Original cited Kaggle record: `https://www.kaggle.com/datasets/aminasalamt/social-media-dataset-2025` | Supplied academic-impact classification file; source unavailable at revision review |
| 5 | Jayanta Nath, [Student Habits vs Academic Performance](https://www.kaggle.com/datasets/jayaantanaath/student-habits-vs-academic-performance), Kaggle | Supplementary synthetic-data configuration-reuse application |

Datasets 1–3 are distributed under Creative Commons Attribution 4.0 in the cited repository records. Attribute the original deposits and related papers when using them. Dataset 4's licence and collection documentation could not be reverified; its exact locally retained reporting input is included at the author's request, without assigning a new licence. Dataset 5's licence and generation documentation were not independently verified during the revision review. The other four inputs are not redistributed in this package.

Source publications: Dataset 1 `10.1109/ACCESS.2026.3663639`; Dataset 2 `10.1007/s10639-022-11196-0`; related Dataset 3 publication `10.1002/hsr2.1788` (linkage to the deposited workbook remains unconfirmed). Repository reuse licences are not participant-consent documentation.

Dataset 2 contains 622 analyzed observations, consistent with the source Methods and descriptive table; `Time` is an undocumented categorical code, not verified hours. Dataset 3 target-defining AP items and total are excluded from predictors. Dataset 4 excludes the specified identifier, country and potentially outcome-proximal fields. Dataset 5 uses 14 predictors to predict `exam_score`, excluding `student_id`. Exact transformations, column names and target construction are implemented in each notebook's `load_dataset` function.

Use `data/dataset4.csv` for Dataset 4; its SHA256 matches the frozen reporting input. No alternative file should silently replace it. The other four tasks can be reproduced when their exact inputs are obtained. Aggregate evidence for all five tasks remains available in this package.
