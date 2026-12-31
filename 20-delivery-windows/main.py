import numpy as np
import matplotlib.pyplot as plt

r = np.random.default_rng(42)
plt.figure(figsize=(7, 3.8))
from sklearn.ensemble import GradientBoostingRegressor

X = r.uniform(1, 20, (1600, 1))
x = X[:, 0]
y = 10 + 3 * x + r.normal(size=len(x)) * (1 + 0.45 * x)
z = X[1200:]
t = y[1200:]
i = z[:, 0].argsort()
lo, hi = [
    GradientBoostingRegressor(loss="quantile", alpha=q, random_state=42)
    .fit(X[:1200], y[:1200])
    .predict(z)
    for q in [0.1, 0.9]
]
print("Coverage:", ((lo <= t) & (t <= hi)).mean())
plt.scatter(z[:, 0], t, s=4)
plt.fill_between(z[i, 0], lo[i], hi[i], alpha=0.25)
plt.xlabel("km")
plt.ylabel("Minutes")
plt.tight_layout()
plt.show()
