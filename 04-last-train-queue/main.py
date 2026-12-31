import numpy as np
import matplotlib.pyplot as plt

r = np.random.default_rng(42)
plt.figure(figsize=(7, 3.8))
t = r.exponential(2, 500).cumsum()
work = r.exponential(1, 500)
for speed in [1.5, 1.9]:
    end = 0
    wait = []
    for a, w in zip(t, work):
        wait.append(max(end - a, 0))
        end = max(a, end) + speed * w
    print("Mean service, P90 wait:", speed, np.percentile(wait, 90))
    plt.plot(wait, label=str(speed))
plt.legend()
plt.ylabel("Wait (min)")
plt.xlabel("Passenger")
plt.tight_layout()
plt.show()
