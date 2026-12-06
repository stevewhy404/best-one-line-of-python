[![make.fun · u-mfnakmal-best-one-line-of-python-04eb5875](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
[![rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/stevewhy404/best-one-line-of-python/rank.svg)](https://make.fun/leaderboard)
[![reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/stevewhy404/best-one-line-of-python/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)

# Best One Line of Python

One line of Python that flattens a nested dict into dotted keys:

```python
flatten=lambda d,p='':{**{p+k:v for k,v in d.items() if not isinstance(v,dict)},**{x:y for k,v in d.items() if isinstance(v,dict) for x,y in flatten(v,p+k+'.').items()}}
```

`flatten({'a': {'b': {'c': 1}}, 'd': 2})` gives `{'a.b.c': 1, 'd': 2}`.

Why this line: flattening nested JSON or config dicts into dotted keys is a
job every Python developer hits (environment variables, flat config files,
dataframe columns), and the usual answer is a ten-line recursive helper.
This does it in one expression — a lambda that calls itself by name, splits
each level into plain values and nested dicts, and merges the two halves with
`{**a, **b}`. No imports, no helpers, 169 characters, and it runs exactly as
written.

`main.py` writes that line to `/output/entry.txt`.
