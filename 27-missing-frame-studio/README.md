# Missing Frame Studio | Masked image reconstruction

**Deep Learning** · Python · CPU · Self-contained

Rebuild the missing central square of synthetic light spots. Score only hidden pixels against their clean values; visible borders are not counted.

All inputs are synthetic or hand-defined. Results illustrate a method, not real-world performance.

## Run

Import `27-missing-frame-studio.ipynb` into Kaggle and select Run All, or install `python -m pip install -r requirements.txt` and run `python main.py` in this directory. No external input or GPU is needed.

## Example local output

```text
Test RMSE: 0.006896813509760818
```

## Reading the result

شبکه از قسمت قابل‌مشاهده تصویر، ۱۶ پیکسل مرکزی را بازسازی می‌کند. سه تصویر به‌ترتیب ورودی، بازسازی و مرجع هستند.
