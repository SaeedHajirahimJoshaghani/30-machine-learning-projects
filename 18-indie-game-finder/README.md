# Indie Game Finder | Cosine similarity

**Machine Learning** · Python · CPU · Self-contained

Rank game profiles against the average of three favorites. Exclude seen titles; the scores measure content similarity rather than predicted enjoyment.

All inputs are synthetic or hand-defined. Results illustrate a method, not real-world performance.

## Run

Import `18-indie-game-finder.ipynb` into Kaggle and select Run All, or install `python -m pip install -r requirements.txt` and run `python main.py` in this directory. No external input or GPU is needed.

## Example local output

```text
Game IDs: [36 13 23 21 25]
```

## Reading the result

هر بازی پنج ویژگی دارد. میانگین سه بازی محبوب نمایهٔ سلیقه است. بازی‌های قبلی از پیشنهادها حذف می‌شوند.
