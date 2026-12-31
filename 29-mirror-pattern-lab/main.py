import numpy as np
import matplotlib.pyplot as plt

r = np.random.default_rng(42)
plt.figure(figsize=(7, 3.8))
from sklearn.neural_network import MLPClassifier
from threadpoolctl import threadpool_limits

a = ((r.permutation(16)[:, None] >> np.arange(4)) & 1).repeat(100, axis=0)
y = r.integers(2, size=len(a))
b = a[:, ::-1].copy()
b[np.arange(len(a)), r.integers(4, size=len(a))] ^= y
X = np.c_[a, b]
# Hold out a separate evaluation set.
cut = 1200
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
plt.bar(["Train", "Unseen prefixes"], [m.score(X[:cut], y[:cut]), m.score(Z, tst)])
plt.ylim(0, 1)
plt.ylabel("Accuracy")
plt.tight_layout()
plt.show()
