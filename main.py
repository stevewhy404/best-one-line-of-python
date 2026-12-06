"""Entry program for Best One Line of Python (u-mfnakmal-best-one-line-of-python-04eb5875).

Writes one line of Python to /output/entry.txt: a recursive lambda that
flattens a nested dict into dotted keys, e.g.
flatten({'a': {'b': {'c': 1}}, 'd': 2}) -> {'a.b.c': 1, 'd': 2}.
"""

import ast
import os

ENTRY = "flatten=lambda d,p='':{**{p+k:v for k,v in d.items() if not isinstance(v,dict)},**{x:y for k,v in d.items() if isinstance(v,dict) for x,y in flatten(v,p+k+'.').items()}}"


def main():
    # The entry must run as written and fit the gate (1-500 chars): refuse
    # to ship a line that fails either check instead of writing it blindly.
    ast.parse(ENTRY)
    assert 1 <= len(ENTRY) <= 500, f"entry is {len(ENTRY)} chars, gate is 1-500"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
