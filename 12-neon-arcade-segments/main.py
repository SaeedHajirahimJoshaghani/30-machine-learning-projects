import numpy as np
import matplotlib.pyplot as plt

r = np.random.default_rng(42)
plt.figure(figsize=(7, 3.8))
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import silhouette_score

X = np.maximum(
    1, r.normal(np.repeat([[4, 15], [18, 25], [7, 70]], 200, axis=0), [2, 7])
)
Z = StandardScaler().fit_transform(X)
c = KMeans(3, n_init=10, random_state=42).fit_predict(Z)
print("Silhouette:", silhouette_score(Z, c))
plt.scatter(*X.T, c=c, s=9)
plt.xlabel("Sessions")
plt.ylabel("Minutes per session")
plt.tight_layout()
plt.show()
