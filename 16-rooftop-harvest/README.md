# Rooftop Harvest | Gradient boosting + permutation

**Machine Learning** · Python · CPU · Self-contained

Estimate greenhouse yield from light, water and humidity plus a decoy variable. Shuffle test columns to measure how much the fitted model relies on each one.

All inputs are synthetic or hand-defined. Results illustrate a method, not real-world performance.

## Run

Import `16-rooftop-harvest.ipynb` into Kaggle and select Run All, or install `python -m pip install -r requirements.txt` and run `python main.py` in this directory. No external input or GPU is needed.

## Example local output

```text
Test R2: 0.8819205922582465
```

## Reading the result

با جابه‌جایی هر ستون آزمون افت امتیاز را بسنج. اهمیت پیش‌بینی به معنی تأثیر علّی نیست. ستون آخر تصادفی است.
