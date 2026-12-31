import numpy as np
import matplotlib.pyplot as plt

r = np.random.default_rng(42)
plt.figure(figsize=(7, 3.8))
from sklearn.neural_network import MLPRegressor
from threadpoolctl import threadpool_limits

X = r.random((4500, 7))
w = X[:, 6:7]
y = (w * X[:, :3] ** 2.2 + (1 - w) * X[:, 3:6] ** 2.2) ** (1 / 2.2)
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
plt.imshow(np.clip([tst[:12], p[:12]], 0, 1), aspect="auto")
plt.yticks([0, 1], ["Target", "Model"])
plt.xticks([])
plt.tight_layout()
plt.show()
