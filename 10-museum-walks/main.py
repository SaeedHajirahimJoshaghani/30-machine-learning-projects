import numpy as np
import matplotlib.pyplot as plt

r = np.random.default_rng(42)
plt.figure(figsize=(7, 3.8))
P = np.array(
    [[0.2, 0.6, 0.2, 0], [0.1, 0.2, 0.6, 0.1], [0, 0.2, 0.3, 0.5], [0.4, 0, 0.1, 0.5]]
)
p = [np.array([1.0, 0, 0, 0])]
for _ in range(10):
    p.append(p[-1] @ P)
print("Final probabilities:", p[-1])
plt.plot(p)
plt.legend(["Hall", "Art", "Space", "Cafe"])
plt.xlabel("Move")
plt.ylabel("Probability")
plt.tight_layout()
plt.show()
