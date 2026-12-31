import numpy as np
import matplotlib.pyplot as plt

r = np.random.default_rng(42)
plt.figure(figsize=(7, 3.8))
from sklearn.ensemble import IsolationForest
from sklearn.metrics import average_precision_score

X = r.lognormal(1, 0.35, (1300, 2))
X[-20:] *= 2.8
m = IsolationForest(random_state=42).fit(X[:900])
s = -m.score_samples(X[900:])
print("Average precision:", average_precision_score(np.arange(400) >= 380, s))
plt.scatter(*X[900:].T, c=s)
plt.colorbar(label="Anomaly score")
plt.xlabel("Size")
plt.ylabel("Mass")
plt.tight_layout()
plt.show()
