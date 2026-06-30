# Standard Library Cheatsheet 📚

The "batteries included" modules you'll reach for constantly.

## `os` & `pathlib` — files & paths
```python
import os
os.getcwd()                      # current dir
os.listdir(".")                  # list files
os.environ.get("HOME")           # env var
os.makedirs("a/b", exist_ok=True)

from pathlib import Path         # modern, preferred
p = Path("data") / "file.txt"    # join with /
p.exists(); p.is_file()
p.read_text(); p.write_text("x")
p.suffix; p.stem; p.name; p.parent
list(Path(".").glob("*.py"))
```

## `json`
```python
import json
json.dumps(obj, indent=2)        # obj -> str
json.loads(text)                 # str -> obj
json.dump(obj, file)             # write to file
json.load(file)                  # read from file
```

## `datetime`
```python
from datetime import datetime, date, timedelta
datetime.now(); date.today()
datetime.now() + timedelta(days=7)
dt.strftime("%Y-%m-%d %H:%M")    # format
datetime.strptime("2026-01-01", "%Y-%m-%d")  # parse
```

## `collections`
```python
from collections import Counter, defaultdict, deque, namedtuple
Counter("banana")               # {'a':3,'n':2,'b':1}
d = defaultdict(list); d["x"].append(1)
q = deque([1,2,3]); q.appendleft(0); q.popleft()
Point = namedtuple("Point", "x y"); Point(1, 2)
```

## `itertools`
```python
import itertools as it
it.chain([1,2], [3,4])          # 1 2 3 4
it.combinations([1,2,3], 2)     # (1,2),(1,3),(2,3)
it.permutations([1,2,3], 2)
it.product([1,2], ["a","b"])
it.groupby(sorted_data, key=...)
it.count(); it.cycle(); it.repeat()
```

## `functools`
```python
from functools import lru_cache, reduce, partial, wraps
@lru_cache(maxsize=None)        # memoize
reduce(lambda a, b: a+b, [1,2,3])   # 6
add5 = partial(add, 5)          # pre-fill args
```

## `re` — regular expressions
```python
import re
re.match(r"\d+", s)             # match at start
re.search(r"\d+", s)            # search anywhere
re.findall(r"\d+", s)           # all matches -> list
re.sub(r"\s+", " ", s)          # replace
re.split(r"[,;]", s)            # split on pattern
```

## `random`
```python
import random
random.random()                 # 0.0..1.0
random.randint(1, 6)            # inclusive
random.choice(seq); random.sample(seq, k)
random.shuffle(lst)             # in place
```

## `math`
```python
import math
math.sqrt(16); math.ceil(4.2); math.floor(4.8)
math.pi; math.e; math.inf
math.gcd(12, 8); math.factorial(5)
```

## `sys` & `argparse` — CLI
```python
import sys
sys.argv                        # command-line args
sys.exit(1)

import argparse
parser = argparse.ArgumentParser()
parser.add_argument("--name")
args = parser.parse_args()
```

## `typing` — type hints
```python
from typing import Optional, Union, Any, Callable
def f(x: list[int], y: dict[str, int]) -> Optional[str]: ...
name: str | None = None         # 3.10+ syntax
```
