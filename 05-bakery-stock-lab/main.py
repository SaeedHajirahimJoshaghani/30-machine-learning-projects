import numpy as np
import matplotlib.pyplot as plt

r = np.random.default_rng(42)
plt.figure(figsize=(7, 3.8))
d = r.poisson(80, (5000, 1))
q = np.arange(55, 111)
cost = (np.maximum(q - d, 0) + 3 * np.maximum(d - q, 0)).mean(0)
print("Best batch:", q[cost.argmin()])
plt.plot(q, cost)
plt.xlabel("Loaves")
plt.ylabel("Mean cost")
plt.tight_layout()
plt.show()
