# Synthetic Sonar | Spectral neural classifier

**Deep Learning** · Python · CPU · Self-contained

Classify three acoustic pulse families by FFT magnitude. Phase and noise vary across examples. This is a simulated signal experiment, not field sonar.

All inputs are synthetic or hand-defined. Results illustrate a method, not real-world performance.

## Run

Import `26-synthetic-sonar.ipynb` into Kaggle and select Run All, or install `python -m pip install -r requirements.txt` and run `python main.py` in this directory. No external input or GPU is needed.

## Example local output

```text
Test accuracy: 0.9916666666666667
```

## Reading the result

فرکانس اصلی بین نمونه‌ها تغییر می‌کند. مدل اندازهٔ طیف را می‌بیند و سه نوع پالس را تشخیص می‌دهد. قطر ماتریس نشان‌دهندهٔ پاسخ‌های درست است.
