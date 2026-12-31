# Telescope Compression | Principal component analysis

**Machine Learning** · Python · CPU · Self-contained

Reconstruct unseen 80-channel spectra from three principal components learned on separate examples. Inspect whether the reconstruction preserves broad peaks and loses noise.

All inputs are synthetic or hand-defined. Results illustrate a method, not real-world performance.

## Run

Import `19-telescope-compression.ipynb` into Kaggle and select Run All, or install `python -m pip install -r requirements.txt` and run `python main.py` in this directory. No external input or GPU is needed.

## Example local output

```text
Test RMSE: 0.06938709636507016
```

## Reading the result

طیف‌های آموزشی را به سه مؤلفه کاهش بده. خطای بازسازی آزمون با خطای بازیابی سیگنال تمیز فرق دارد.
