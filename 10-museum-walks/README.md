# Museum Walks | Markov chain

**Data Science** · Python · CPU · Self-contained

Propagate visitor probabilities through four rooms with a fixed transition matrix. Compare room occupancy after ten moves, not cumulative visits.

All inputs are synthetic or hand-defined. Results illustrate a method, not real-world performance.

## Run

Import `10-museum-walks.ipynb` into Kaggle and select Run All, or install `python -m pip install -r requirements.txt` and run `python main.py` in this directory. No external input or GPU is needed.

## Example local output

```text
Final probabilities: [0.18717756 0.21017304 0.28008658 0.32256282]
```

## Reading the result

هر سطر ماتریس احتمال حرکت از یک اتاق است. بردار پایانی توزیع بازدیدکنندگان پس از ده حرکت است، نه تعداد کل بازدیدها.
