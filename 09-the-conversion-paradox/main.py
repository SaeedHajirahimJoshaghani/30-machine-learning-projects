import numpy as np
import matplotlib.pyplot as plt

r = np.random.default_rng(42)
plt.figure(figsize=(7, 3.8))
n = np.array([[900, 100], [100, 900]])
k = np.array([[270, 5], [35, 90]])
p = np.column_stack((k / n, k.sum(1) / n.sum(1)))
print("A and B rates:", p)
for i in range(2):
    plt.bar(np.arange(3) + 0.36 * i, p[i], 0.36, label="AB"[i])
plt.xticks(np.arange(3) + 0.18, ["Desktop", "Mobile", "All"])
plt.legend()
plt.ylabel("Conversion")
plt.tight_layout()
plt.show()
