import numpy as np
import matplotlib.pyplot as plt

r = np.random.default_rng(42)
plt.figure(figsize=(7, 3.8))
a, b = r.binomial(1, [0.10, 0.13], (2000, 2)).T
d = r.choice(b, (1000, 2000)).mean(1) - r.choice(a, (1000, 2000)).mean(1)
print(
    "B-A in percentage points, 95% CI:",
    100 * (b.mean() - a.mean()),
    np.percentile(100 * d, [2.5, 97.5]),
)
plt.hist(100 * d, 35)
plt.axvline(0, color="red")
plt.xlabel("Percentage points")
plt.tight_layout()
plt.show()
