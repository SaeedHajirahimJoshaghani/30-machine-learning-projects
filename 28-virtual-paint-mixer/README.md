# Virtual Paint Mixer | Neural function approximation

**Deep Learning** · Python · CPU · Self-contained

Approximate nonlinear blending of two RGB colors in a simplified gamma space. Compare predicted swatches with analytic targets. This is not a physical pigment model.

All inputs are synthetic or hand-defined. Results illustrate a method, not real-world performance.

## Run

Import `28-virtual-paint-mixer.ipynb` into Kaggle and select Run All, or install `python -m pip install -r requirements.txt` and run `python main.py` in this directory. No external input or GPU is needed.

## Example local output

```text
Test RMSE: 0.01537961161576819
```

## Reading the result

شبکه دو رنگ و نسبت ترکیب را می‌گیرد. سطر بالا رنگ هدف و سطر پایین رنگ پیش‌بینی‌شده است. خطا پیش از محدود کردن رنگ‌ها محاسبه می‌شود.
