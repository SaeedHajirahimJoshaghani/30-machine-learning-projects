import numpy as np
import matplotlib.pyplot as plt

r = np.random.default_rng(42)
plt.figure(figsize=(7, 3.8))
x = r.normal(size=240)
x[120:] += 0.8
s = [0.0]
for v in x:
    s.append(max(0, s[-1] + v - 0.35))
hits = np.flatnonzero(np.array(s[1:]) > 8)
print("First alarm:", hits[0] if hits.size else None)
plt.plot(s[1:])
plt.axhline(8, color="red")
plt.axvline(120, ls=":")
plt.ylabel("CUSUM")
plt.xlabel("Sample")
plt.tight_layout()
plt.show()
