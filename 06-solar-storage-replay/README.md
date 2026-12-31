# Solar Storage Replay | Energy balance

**Data Science** · Python · CPU · Self-contained

Replay one day of solar generation and consumption with a capacity-limited battery. Compare grid purchases with and without storage, assuming an empty start and no losses.

All inputs are synthetic or hand-defined. Results illustrate a method, not real-world performance.

## Run

Import `06-solar-storage-replay.ipynb` into Kaggle and select Run All, or install `python -m pip install -r requirements.txt` and run `python main.py` in this directory. No external input or GPU is needed.

## Example local output

```text
Grid kWh before / after: 22.814797464401472 17.814797464401472
```

## Reading the result

هر گام یک ساعت است. باتری از صفر شروع می‌کند و تا سقف پنج کیلووات‌ساعت شارژ می‌شود. اتلاف انرژی لحاظ نشده است.
