import numpy as np
import matplotlib.pyplot as plt

r = np.random.default_rng(42)
plt.figure(figsize=(7, 3.8))
from sklearn.ensemble import GradientBoostingRegressor
from sklearn.inspection import permutation_importance

X = r.random((1300, 4))
a, b, c, _ = X.T
y = 20 + 8 * a - 18 * (b - 0.6) ** 2 + 4 * a * c + r.normal(size=len(a))
m = GradientBoostingRegressor(random_state=42).fit(X[:1000], y[:1000])
v = permutation_importance(m, X[1000:], y[1000:], random_state=42)
print("Test R2:", m.score(X[1000:], y[1000:]))
plt.bar(
    ["Light", "Water", "Humidity", "Noise"], v.importances_mean, yerr=v.importances_std
)
plt.ylabel("R2 drop")
plt.tight_layout()
plt.show()
