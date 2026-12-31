import numpy as np
import matplotlib.pyplot as plt

r = np.random.default_rng(42)
plt.figure(figsize=(7, 3.8))
from sklearn.neural_network import MLPRegressor
from threadpoolctl import threadpool_limits

u = np.arange(3000)
v = np.sin(u * np.pi / 12) + 0.4 * np.cos(u * np.pi / 84) + r.normal(0, 0.14, len(u))
w = np.lib.stride_tricks.sliding_window_view(v, 25)
X, y = w[:, :24], w[:, 24]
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
print("Seasonal RMSE:", np.sqrt(np.mean((Z[:, 0] - tst) ** 2)))
plt.plot(tst[:100])
plt.plot(p[:100])
plt.legend(["Observed", "One step ahead"])
plt.tight_layout()
plt.show()
