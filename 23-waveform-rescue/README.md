# Waveform Rescue | Denoising autoencoder

**Deep Learning** · Python · CPU · Self-contained

Train a bottleneck network to map noisy waves to their clean counterparts. Compare test RMSE before and after denoising; the signal family is restricted to smooth sinusoids.

All inputs are synthetic or hand-defined. Results illustrate a method, not real-world performance.

## Run

Import `23-waveform-rescue.ipynb` into Kaggle and select Run All, or install `python -m pip install -r requirements.txt` and run `python main.py` in this directory. No external input or GPU is needed.

## Example local output

```text
Test RMSE: 0.13696435317420796
Raw RMSE: 0.45088385953922716
```

## Reading the result

شبکه از ۴۸ ورودی به گلوگاه هشت‌تایی و دوباره به ۴۸ خروجی می‌رسد. خطا را نسبت به موج تمیز بسنج.
