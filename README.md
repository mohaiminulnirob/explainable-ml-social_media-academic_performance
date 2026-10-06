# Explainable Machine Learning for Social Media and Academic Performance

A reusable prediction and explanation workflow for social-media and academic-outcome datasets. The revised implementation combines training-fitted preprocessing, feature selection, repeated nested model selection, ensemble comparisons and checked SHAP attribution across four classification/regression tasks, with a supplementary synthetic-data application.

## Revision implementation

Use **[Heliyon-First-Revision](Heliyon-First-Revision/)** for the revised analyses. The original `pipeline_dataset*.ipynb` notebooks and HTML files at the repository root are retained as the earlier implementation.

- [README](Heliyon-First-Revision/README.md): overview and execution commands.
- [Usage guide](Heliyon-First-Revision/docs/HOW_TO_USE.md): installation, input verification and reproduction steps.
- [File guide](Heliyon-First-Revision/docs/FILE_GUIDE.md): contents of notebooks, configurations, results and figures.
- [Data sources](Heliyon-First-Revision/docs/DATA_SOURCES.md): dataset references and input information.

The revision folder includes five executable notebooks, recorded environments, aggregate results, publication assets and the exact Dataset 4 input. Install the corresponding requirements, specify the input path and run the matching notebook or `run_analysis.py` in full mode. See the usage guide for complete instructions.

Results and SHAP explanations describe task-specific predictions and associations. Optional CNN/LSTM components were not evaluated in the reporting runs; temporal applications require separate evaluation.

## Contributors

[Mohaiminul Nirob](https://github.com/mohaiminulnirob) · [Hazera Akter Ritu](https://github.com/Hazerakteritu) · [Mst. Sadia Nusrat Munny](https://github.com/sadianusratmunny51) · [Shikha Begum](https://github.com/shikha1352)
