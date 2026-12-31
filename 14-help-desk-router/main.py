import numpy as np
import matplotlib.pyplot as plt

r = np.random.default_rng(42)
plt.figure(figsize=(7, 3.8))
from sklearn.pipeline import make_pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

X = [
    "refund payment",
    "wrong invoice",
    "payment invoice",
    "reset password",
    "login error",
    "password login",
    "track parcel",
    "shipping delay",
    "parcel shipping",
]
m = make_pipeline(TfidfVectorizer(), LogisticRegression()).fit(
    X, np.repeat(["bill", "access", "ship"], 3)
)
p = m.predict(["payment failed", "login failed", "late parcel", "refund shipping"])
print("Routes:", p)
plt.bar(*np.unique(p, return_counts=True))
plt.ylabel("Assigned tickets")
plt.tight_layout()
plt.show()
