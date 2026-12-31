import numpy as np
import matplotlib.pyplot as plt

r = np.random.default_rng(42)
plt.figure(figsize=(7, 3.8))
from sklearn.decomposition import PCA

x = np.linspace(0, 1, 80)
peaks = np.exp(-90 * (x - np.array([[0.2], [0.5], [0.8]])) ** 2)
X = r.random((500, 3)) @ peaks + r.normal(0, 0.07, (500, 80))
m = PCA(3, svd_solver="full").fit(X[:400])
z = X[400:]
p = m.inverse_transform(m.transform(z))
print("Test RMSE:", np.sqrt(((p - z) ** 2).mean()))
plt.plot(x, z[0])
plt.plot(x, p[0])
plt.legend(["Observed", "Rebuilt"])
plt.xlabel("Relative wavelength")
plt.tight_layout()
plt.show()
