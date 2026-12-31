# Robot Wrist | Multi-output neural regression

**Deep Learning** · Python · CPU · Self-contained

Predict the endpoint of a two-link arm from two joint angles. Evaluate both coordinates jointly and inspect the spatial error of individual predictions.

All inputs are synthetic or hand-defined. Results illustrate a method, not real-world performance.

## Run

Import `24-robot-wrist.ipynb` into Kaggle and select Run All, or install `python -m pip install -r requirements.txt` and run `python main.py` in this directory. No external input or GPU is needed.

## Example local output

```text
Test RMSE: 0.021813444854942108
```

## Reading the result

طول دو بازو یک و شش‌دهم است. زاویهٔ دوم نسبت به بازوی اول تعریف می‌شود. دو خروجی مختصات نوک بازو هستند.
