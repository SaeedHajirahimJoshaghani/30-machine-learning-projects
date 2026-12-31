# Subscription Clock | Cohort retention

**Data Science** · Python · CPU · Self-contained

Follow six signup cohorts with distinct monthly churn rates. Compare rows at the same age; this simulation assumes no reactivation.

All inputs are synthetic or hand-defined. Results illustrate a method, not real-world performance.

## Run

Import `03-subscription-clock.ipynb` into Kaggle and select Run All, or install `python -m pip install -r requirements.txt` and run `python main.py` in this directory. No external input or GPU is needed.

## Example local output

```text
Month 11: [0.084 0.134 0.188 0.25  0.36  0.54 ]
```

## Reading the result

هر سطر یک گروه ثبت‌نام است. ستون‌ها ماه‌های بعد از عضویت‌اند. رنگ روشن‌تر یعنی سهم بیشتری از اعضای اولیه باقی مانده‌اند.
