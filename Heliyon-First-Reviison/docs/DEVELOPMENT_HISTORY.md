# Reporting selection and development history

The reporting identities in `REPORTING_MANIFEST.json` identify the retained implementation and results. A reporting freeze documents the chosen evidence; it is not preregistration.

The analysis underwent iterative development after inspecting internal-holdout results. For Dataset 3, a subsequent stacking class-weight experiment selected a balanced combiner: Low AP recall increased from 0/13 to 10/13 while accuracy decreased from 80.26% to 60.53%. After review, the preceding common unweighted implementation was restored for reporting. The selected AdaBoost classifier identified 3/13 Low AP cases; the retained Stacking model identified none. The experiment and its executed notebook remain in the local revision archive, separate from this final reporting package.

Dataset 5's configuration was recorded before fitting that supplementary application. The original protocol's status field describes its state when recorded; the final reporting manifest documents the subsequent completed run. The technical amendment is retained alongside the protocol. The application demonstrates configuration reuse on a supplied synthetic dataset, not new real-world external validation.
