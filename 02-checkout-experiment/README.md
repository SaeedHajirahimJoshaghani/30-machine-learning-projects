# Checkout Experiment | Bootstrap A/B

**Data Science** · Python · CPU · Self-contained

Estimate the difference in conversion rates for two independent checkout variants. The percentile interval captures sampling variation under resampling, not the effect of changing the audience.

All inputs are synthetic or hand-defined. Results illustrate a method, not real-world performance.

## Run

Import `02-checkout-experiment.ipynb` into Kaggle and select Run All, or install `python -m pip install -r requirements.txt` and run `python main.py` in this directory. No external input or GPU is needed.

## Example local output

```text
B-A in percentage points, 95% CI: 2.1000000000000005 [0.14875 4.1025 ]
```

## Reading the result

اختلاف نرخ خرید نسخهٔ دوم و اول را با بازنمونه‌گیری بسنج. اگر بازه شامل صفر باشد جهت اثر روشن نیست.
