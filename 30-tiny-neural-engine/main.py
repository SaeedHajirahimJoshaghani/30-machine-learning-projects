import numpy as np
import matplotlib.pyplot as plt

r = np.random.default_rng(42)
plt.figure(figsize=(7, 3.8))
X = r.uniform(-1, 1, (1600, 2))
y = (X[:, 0:1] * X[:, 1:2] < 0).astype(float)
A, B, C = [r.normal(0, 0.45, shape) for shape in [(3, 16), (17, 8), (9, 1)]]


def bias(x):
    return np.c_[x, np.ones(len(x))]


def forward(x):
    h = np.tanh(bias(x) @ A)
    g = np.tanh(bias(h) @ B)
    return h, g, 1 / (1 + np.exp(-bias(g) @ C))


x, t = X[:1200], y[:1200]
loss = []
for step in range(500):
    h, g, p = forward(x)
    d = (p - t) / len(x)
    e = (d @ C[:-1].T) * (1 - g * g)
    f = (e @ B[:-1].T) * (1 - h * h)
    C -= 0.5 * bias(g).T @ d
    B -= 0.5 * bias(h).T @ e
    A -= 0.5 * bias(x).T @ f
    loss.append(-np.mean(t * np.log(p + 1e-12) + (1 - t) * np.log(1 - p + 1e-12)))
print("Test accuracy:", np.mean((forward(X[1200:])[2] > 0.5) == y[1200:]))
plt.plot(loss)
plt.xlabel("Step")
plt.ylabel("Training cross-entropy")
plt.tight_layout()
plt.show()
