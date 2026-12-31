import numpy as np
import matplotlib.pyplot as plt

r = np.random.default_rng(42)
plt.figure(figsize=(7, 3.8))
from sklearn.neural_network import MLPClassifier
from threadpoolctl import threadpool_limits

y = r.integers(3, size=2400)
a, b = np.indices((10, 10))
k = r.integers(2, 8, (len(y), 1, 1))
X = np.where(
    y[:, None, None] == 0,
    a == k,
    np.where(y[:, None, None] == 1, b == k, a - b == k - 5),
)
X = X.reshape(len(y), 100) + r.normal(0, 0.35, (len(y), 100))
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
for i in range(6):
    ax = plt.subplot(2, 3, i + 1)
    ax.imshow(Z[i].reshape(10, 10), cmap="gray")
    ax.set_title(f"{tst[i]} -> {p[i]}")
    ax.axis("off")
plt.tight_layout()
plt.show()
