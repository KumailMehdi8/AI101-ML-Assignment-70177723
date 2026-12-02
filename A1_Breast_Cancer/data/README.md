# Data: Breast Cancer Wisconsin (Diagnostic) (UCI id 17)

Nothing to download and nothing committed: the dataset ships with scikit-learn and the notebook loads it with

```python
from sklearn.datasets import load_breast_cancer
raw = load_breast_cancer(as_frame=True)
```

569 samples x 30 real-valued features; target 212 malignant / 357 benign.
Note: scikit-learn codes 0 = malignant, 1 = benign; the notebook re-codes so that malignant = 1 (positive class).

Original source: https://archive.ics.uci.edu/dataset/17/breast+cancer+wisconsin+diagnostic (CC BY 4.0).
Alternative: `from ucimlrepo import fetch_ucirepo; fetch_ucirepo(id=17)`.

Citation: W. H. Wolberg, W. N. Street and O. L. Mangasarian, Breast Cancer Wisconsin (Diagnostic), UCI Machine Learning Repository, 1995. doi:10.24432/C5DW2B.
