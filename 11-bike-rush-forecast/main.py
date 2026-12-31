import numpy as np
import matplotlib.pyplot as plt

r = np.random.default_rng(42)
plt.figure(figsize=(7, 3.8))
from sklearn.ensemble import RandomForestRegressor

t = np.arange(24 * 42)
h = t % 24
temp = r.normal(21, 5, len(t))
X = np.c_[h, t // 24 % 7, temp]
y = r.poisson(5 + np.maximum(temp, 0) + 50 * np.isin(h, [8, 17]) * (t // 24 % 7 < 5))
m = RandomForestRegressor(80, random_state=42).fit(X[:-168], y[:-168])
p = m.predict(X[-168:])
z = y[-168:]
print("MAE model / yesterday:", abs(p - z).mean(), abs(y[-192:-24] - z).mean())
plt.plot(z)
plt.plot(p)
plt.legend(["Actual", "Forecast"])
plt.xlabel("Hour")
plt.tight_layout()
plt.show()
