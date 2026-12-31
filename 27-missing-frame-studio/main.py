import numpy as np
import matplotlib.pyplot as plt

r = np.random.default_rng(42)
plt.figure(figsize=(7, 3.8))
from sklearn.neural_network import MLPRegressor
from threadpoolctl import threadpool_limits

a, b = np.indices((12, 12))
u, v = r.uniform(3, 8, (2, 2200, 1, 1))
img = np.exp(-((a - u) ** 2 + (b - v) ** 2) / 9)
mask = (abs(a - 5.5) < 2) & (abs(b - 5.5) < 2)
X, y = img[:, ~mask], img[:, mask]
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
out = np.zeros((12, 12))
out[~mask] = Z[0]
tiles = [out.copy()]
for values in [p[0], tst[0]]:
    out[mask] = values
    tiles.append(out.copy())
plt.imshow(np.hstack(tiles), vmin=0, vmax=1)
plt.axis("off")
plt.title("Masked / Rebuilt / Original")
plt.tight_layout()
plt.show()
