# Explainable Machine Learning for Social Media and Academic Performance

This repository contains the implementation of a research work on explainable machine learning for studying how social media behavior and related student characteristics are associated with academic performance. The notebooks implement the research analyses for tabular datasets and combine predictive modeling with model interpretation so that important behavioral and academic factors can be examined.

## Framework Overview

Each pipeline generally performs the following steps:

1. Loads a tabular dataset from a CSV file.
2. Inspects and prepares the data, including handling missing values and categorical features.
3. Splits the data into training and held-out test sets.
4. Scales features, addresses class imbalance with SMOTE where appropriate, and selects informative features with recursive feature elimination (RFE).
5. Trains and compares several models, including logistic regression, support vector machines, random forests, Extra Trees, XGBoost, LightGBM, K-nearest neighbors, naive Bayes, neural-network models, and custom ELM/CNN/LSTM estimators where applicable.
6. Evaluates individual models and ensemble strategies using classification or regression metrics, confusion matrices, ROC curves, and bootstrap comparisons.
7. Applies SHAP (SHapley Additive exPlanations) to explain feature influence and produce global importance, summary, dependence, and local waterfall plots.

The explanations show both the magnitude and direction of feature effects. This makes it possible to identify which social media behaviors are associated with predicted academic outcomes and whether they increase or decrease a prediction.

## Notebooks

| Notebook                                             | Main explainability analysis                                                             |
| ---------------------------------------------------- | ---------------------------------------------------------------------------------------- |
| [`pipeline_dataset1.ipynb`](pipeline_dataset1.ipynb) | Exact TreeExplainer analysis for Extra Trees multiclass productivity-impact predictions. |
| [`pipeline_dataset2.ipynb`](pipeline_dataset2.ipynb) | KernelExplainer analysis for KNN regression and GPA prediction.                          |
| [`pipeline_dataset3.ipynb`](pipeline_dataset3.ipynb) | KernelExplainer analysis for AdaBoost multiclass predictions.                            |
| [`pipeline_dataset4.ipynb`](pipeline_dataset4.ipynb) | Extra Trees binary-classification pipeline with SHAP-based interpretation.               |

## Reproducing the Research Work

The notebooks use Python and common data-science libraries, including pandas, NumPy, scikit-learn, imbalanced-learn, XGBoost, LightGBM, TensorFlow, matplotlib, seaborn, SciPy, and SHAP.

1. Open a notebook in Jupyter or VS Code.
2. Update its `DATA_PATH` value to point to the intended CSV dataset.
3. Install the libraries listed in the first notebook cell if they are not already available.
4. Run the notebook from top to bottom to train models, compare results, and generate SHAP visualizations.

The generated plots are saved in the working directory using descriptive filenames.

## Contributors

- [Mohaiminul Nirob](https://github.com/mohaiminulnirob)
- [Hazera Akter Ritu](https://github.com/Hazerakteritu)
- [Mst. Sadia Nusrat Munny](https://github.com/sadianusratmunny51)
- [Shikha Begum](https://github.com/shikha1352)
