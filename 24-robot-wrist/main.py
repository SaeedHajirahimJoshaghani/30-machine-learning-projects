import numpy as np
import matplotlib.pyplot as plt

r = np.random.default_rng(42)
plt.figure(figsize=(7, 3.8))
from sklearn.neural_network import MLPRegressor
from threadpoolctl import threadpool_limits

X = r.uniform(-np.pi, np.pi, (4000, 2))
a, b = X.T
y = np.c_[np.cos(a) + 0.6 * np.cos(a + b), np.sin(a) + 0.6 * np.sin(a + b)]
# Hold out a separate evaluation set.
cut = int(0.8 * len(X))
Z, tst = X[cut:], y[cut:]
m = MLPRegressor(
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
print("Test RMSE:", np.sqrt(np.mean((p - tst) ** 2)))
plt.scatter(*tst[:80].T, s=12)
plt.scatter(*p[:80].T, marker="+")
plt.legend(["True", "Estimated"])
plt.axis("equal")
plt.tight_layout()
plt.show()
