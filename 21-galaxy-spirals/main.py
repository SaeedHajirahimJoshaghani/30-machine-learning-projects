import numpy as np
import matplotlib.pyplot as plt

r = np.random.default_rng(42)
plt.figure(figsize=(7, 3.8))
from sklearn.neural_network import MLPClassifier
from threadpoolctl import threadpool_limits

y = r.integers(2, size=3000)
u = r.uniform(0.15, 1, len(y))
t = 7 * u + np.pi * y
X = u[:, None] * np.c_[np.cos(t), np.sin(t)] + r.normal(0, 0.04, (len(y), 2))
# Hold out a separate evaluation set.
cut = int(0.8 * len(X))
Z, tst = X[cut:], y[cut:]
m = MLPClassifier(
    hidden_layer_sizes=(64, 32),
    learning_rate_init=0.005,
    max_iter=450,
    early_stopping=True,
    n_iter_no_change=22,
    random_state=42,
)
with threadpool_limits(limits=1):
    m.fit(X[:cut], y[:cut])
    p = m.predict(Z)
print("Test accuracy:", np.mean(p == tst))
plt.scatter(*Z.T, c=tst, s=8)
plt.scatter(*Z[p != tst].T, marker="x", color="red")
plt.axis("equal")
plt.tight_layout()
plt.show()
