import numpy as np
import matplotlib.pyplot as plt

r = np.random.default_rng(42)
plt.figure(figsize=(7, 3.8))
from sklearn.svm import SVC

y = r.integers(2, size=900)
t = r.uniform(0, 2 * np.pi, 900)
X = (1 + y[:, None]) * np.c_[np.cos(t), np.sin(t)] + r.normal(0, 0.23, (900, 2))
m = SVC(gamma=1).fit(X[:700], y[:700])
print("Test accuracy:", m.score(X[700:], y[700:]))
a, b = np.mgrid[-3:3:120j, -3:3:120j]
plt.contourf(a, b, m.predict(np.c_[a.ravel(), b.ravel()]).reshape(a.shape), alpha=0.25)
plt.scatter(*X[700:].T, c=y[700:], s=10)
plt.axis("equal")
plt.tight_layout()
plt.show()
