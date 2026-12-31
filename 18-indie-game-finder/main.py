import numpy as np
import matplotlib.pyplot as plt

r = np.random.default_rng(42)
plt.figure(figsize=(7, 3.8))
from sklearn.metrics.pairwise import cosine_similarity

X = r.random((60, 5))
liked = [1, 8, 19]
s = cosine_similarity(X, X[liked].mean(0, keepdims=True)).ravel()
s[liked] = -1
ids = s.argsort()[-5:][::-1]
print("Game IDs:", ids)
plt.bar(ids.astype(str), s[ids])
plt.xlabel("Game ID")
plt.ylabel("Similarity")
plt.tight_layout()
plt.show()
