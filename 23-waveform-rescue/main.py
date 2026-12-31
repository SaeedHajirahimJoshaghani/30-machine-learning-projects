import numpy as np
import matplotlib.pyplot as plt

r = np.random.default_rng(42)
plt.figure(figsize=(7, 3.8))
from sklearn.neural_network import MLPRegressor
from threadpoolctl import threadpool_limits

u = np.linspace(0, 2 * np.pi, 48)
y = np.sin(r.uniform(0.8, 2, (2200, 1)) * u + r.uniform(0, 6.28, (2200, 1)))
X = y + r.normal(0, 0.45, y.shape)
# Hold out a separate evaluation set.
cut = int(0.8 * len(X))
Z, tst = X[cut:], y[cut:]
m = MLPRegressor(
    hidden_layer_sizes=(48, 8, 48),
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
print("Raw RMSE:", np.sqrt(np.mean((Z - tst) ** 2)))
plt.plot(Z[0], alpha=0.5)
plt.plot(tst[0])
plt.plot(p[0])
plt.legend(["Noisy", "Clean", "Recovered"])
plt.tight_layout()
plt.show()
