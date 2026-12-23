# Machine Learning from Scratch

Graduate ML coursework by Keerthan Suresh (Wright State University), presented as reproducible NumPy/Pandas notebooks rather than submitted homework templates.

| Notebook | Topics |
|---|---|
| [Clustering](notebooks/clustering.ipynb) | K-means, fuzzy C-means, centroid separation and within-cluster diameter; 3–5 feature comparisons |
| [Logistic regression](notebooks/logistic_regression.ipynb) | EDA, sigmoid, binary cross-entropy and mean-squared-error gradient descent, confusion matrix, forward selection, feature scaling |

## Run

```bash
python -m venv .venv
# Activate the environment for your OS, then:
pip install -r requirements.txt
python generate_data.py
jupyter notebook notebooks
```

Open either notebook and run from top to bottom. The synthetic CSV is generated from a fixed random seed and is not derived from the instructor dataset or actual student records. It uses the same feature names for compatibility. No medical conclusions should be drawn from the fictional data.

## Portfolio edition changes

- Fixed the undefined bias-augmented matrix `X_b` in the first regression experiment.
- The model comparison reuses the features selected in the preceding experiment rather than hardcoding a historical list.
- The original algorithms are retained; output cells, student data, and instructor-only documents are not redistributed.
- The clustering notebook's index uses centroid distance rather than minimum point-to-point distance; it is a centroid-based variant of Dunn's index.
- Training accuracy and forward-selection scores are in-sample educational metrics, not evidence of out-of-sample performance.

## Test

```bash
python -m unittest discover -s tests -v
```

This runs both notebooks on fictional data using a noninteractive plotting backend.
