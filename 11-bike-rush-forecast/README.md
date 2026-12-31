# Bike Rush Forecast | Random forest regression

**Machine Learning** · Python · CPU · Self-contained

Forecast hourly rentals from calendar cycles and known temperatures. Evaluate on the last week against a daily seasonal baseline; future temperatures are assumed available.

All inputs are synthetic or hand-defined. Results illustrate a method, not real-world performance.

## Run

Import `11-bike-rush-forecast.ipynb` into Kaggle and select Run All, or install `python -m pip install -r requirements.txt` and run `python main.py` in this directory. No external input or GPU is needed.

## Example local output

```text
MAE model / yesterday: 5.848660714285715 9.44047619047619
```

## Reading the result

هفتهٔ آخر را برای آزمون کنار بگذار. خطای مطلق کمتر از پیش‌بینی همان ساعت دیروز یعنی بهبود نسبت به مبنا.
