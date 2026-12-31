import numpy as np
import matplotlib.pyplot as plt

r = np.random.default_rng(42)
plt.figure(figsize=(7, 3.8))
life = r.geometric(np.linspace(0.2, 0.06, 6)[:, None], (6, 500))
ret = (life[:, :, None] > np.arange(12)).mean(1)
print("Month 11:", ret[:, -1])
plt.imshow(ret, vmin=0, vmax=1)
plt.colorbar(label="Retention")
plt.xlabel("Months since signup")
plt.ylabel("Cohort")
plt.tight_layout()
plt.show()
