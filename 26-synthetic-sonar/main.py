import numpy as np
import matplotlib.pyplot as plt

r = np.random.default_rng(42)
plt.figure(figsize=(7, 3.8))
from sklearn.neural_network import MLPClassifier
from threadpoolctl import threadpool_limits
from sklearn.metrics import ConfusionMatrixDisplay

y = r.integers(3, size=2400)
u = np.arange(64) / 64
f = r.integers(4, 10, (len(y), 1))
a = 2 * np.pi * f * u + r.uniform(0, 6.28, f.shape)
s = np.sin(a) + 0.5 * np.sin((y[:, None] + 2) * a) + r.normal(0, 0.55, a.shape)
X = abs(np.fft.rfft(s)) / 8
# Hold out a separate evaluation set.
cut = int(0.8 * len(X))
Z, tst = X[cut:], y[cut:]
m = MLPClassifier(
    hidden_layer_sizes=(64, 32),
    learning_rate_init=0.005,
    max_iter=450,
    early_stopping=True,
    n_iter_no_change=22,
    random_state=42,
)
with threadpool_limits(limits=1):
    m.fit(X[:cut], y[:cut])
    p = m.predict(Z)
print("Test accuracy:", np.mean(p == tst))
ConfusionMatrixDisplay.from_predictions(tst, p, ax=plt.gca(), cmap="Blues")
plt.tight_layout()
plt.show()
