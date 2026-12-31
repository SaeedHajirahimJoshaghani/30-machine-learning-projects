import numpy as np
import matplotlib.pyplot as plt

r = np.random.default_rng(42)
plt.figure(figsize=(7, 3.8))
t = np.arange(400) / 200
x = np.sin(14 * np.pi * t) + 0.6 * np.cos(46 * np.pi * t) + r.normal(0, 1, 400)
f = np.fft.rfftfreq(len(t), 1 / 200)
power = abs(np.fft.rfft(x)) ** 2
print("Top Hz:", f[power.argsort()[-2:]])
plt.plot(f, power)
plt.xlabel("Hz")
plt.ylabel("Power (raw)")
plt.tight_layout()
plt.show()
