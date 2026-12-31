import numpy as np
import matplotlib.pyplot as plt

r = np.random.default_rng(42)
plt.figure(figsize=(7, 3.8))
coffee = r.random(2000) < 0.4
cake = r.random(2000) < np.where(coffee, 0.55, 0.18)
a, b = cake.mean(), cake[coffee].mean()
print("Lift:", b / a)
plt.bar(["All", "Coffee buyers"], [a, b])
plt.ylabel("Cake purchase rate")
plt.tight_layout()
plt.show()
