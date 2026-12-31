# Night Bus Pulse | Sliding-window MLP

**Deep Learning** · Python · CPU · Self-contained

Forecast the next hourly demand index from the last 24 observations. Use chronological one-step testing with observed history, not recursive forecasting.

All inputs are synthetic or hand-defined. Results illustrate a method, not real-world performance.

## Run

Import `25-night-bus-pulse.ipynb` into Kaggle and select Run All, or install `python -m pip install -r requirements.txt` and run `python main.py` in this directory. No external input or GPU is needed.

## Example local output

```text
Test RMSE: 0.1764013438016114
Seasonal RMSE: 0.32251611524181656
```

## Reading the result

هر پنجره فقط ۲۴ ساعت گذشته را دارد. برای هر ساعت جدید مقدار واقعی ساعت قبل در دسترس است. مبنا همان ساعت دیروز است.
