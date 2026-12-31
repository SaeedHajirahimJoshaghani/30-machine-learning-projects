import numpy as np
import matplotlib.pyplot as plt

r = np.random.default_rng(42)
plt.figure(figsize=(7, 3.8))
from sklearn.cluster import KMeans

y, x = np.mgrid[0:1:90j, 0:1:140j]
a = np.dstack([x * y, 1 - y, 0.5 + 0.4 * np.sin(12 * x + y * 6)])
m = KMeans(8, n_init=3, random_state=42).fit(a.reshape(-1, 3))
b = m.cluster_centers_[m.labels_].reshape(a.shape)
print("RGB MAE:", abs(a - b).mean())
plt.imshow(np.hstack([a, b]))
plt.axis("off")
plt.title("Original vs 8 colors")
plt.tight_layout()
plt.show()
