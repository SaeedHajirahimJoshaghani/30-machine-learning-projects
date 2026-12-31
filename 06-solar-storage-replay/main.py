import numpy as np
import matplotlib.pyplot as plt

r = np.random.default_rng(42)
plt.figure(figsize=(7, 3.8))
h = np.arange(24)
net = 4 * np.maximum(0, np.sin((h - 6) * np.pi / 12)) - r.uniform(1, 2, 24)
b = grid = 0
levels = []
for x in net:
    grid += max(0, -b - x)
    b = np.clip(b + x, 0, 5)
    levels.append(b)
print("Grid kWh before / after:", np.maximum(-net, 0).sum(), grid)
plt.step(h, levels, where="mid")
plt.ylabel("Battery kWh")
plt.xlabel("Hour")
plt.tight_layout()
plt.show()
