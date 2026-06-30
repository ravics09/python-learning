"""
Lesson 08 — Modules, Packages & Imports
========================================

How to organize and reuse code across files.

JS MAP:
  import { x } from './file'      -> from file import x
  import x from './file'          -> import file  (then file.x)
  export                          -> (nothing — everything is importable)
  module.exports                  -> (nothing needed)
"""

# ---------------------------------------------------------------------------
# Importing from the standard library
# ---------------------------------------------------------------------------
import math
print(math.sqrt(16))            # 4.0
print(math.pi)

# Import specific names
from math import ceil, floor
print(ceil(4.1), floor(4.9))    # 5 4

# Import with an alias (very common for big libs)
import datetime as dt
print(dt.date.today())

# Import everything (avoid this — pollutes namespace)
# from math import *

# ---------------------------------------------------------------------------
# Useful standard-library modules to know
# ---------------------------------------------------------------------------
import json
data = {"name": "Ravi", "stack": "MERN"}
text = json.dumps(data)         # JS: JSON.stringify
print(text)
print(json.loads(text))         # JS: JSON.parse

import os
print(os.getcwd())              # current working directory
# os.environ.get("HOME")        # read env vars

from pathlib import Path        # modern file-path handling
here = Path(__file__)
print(here.name)                # 08_modules.py

import random
print(random.randint(1, 100))
print(random.choice(["a", "b", "c"]))

from collections import Counter, defaultdict
print(Counter("banana"))        # {'a': 3, 'n': 2, 'b': 1}

# ---------------------------------------------------------------------------
# Creating your own module:
#
#   # mymath.py
#   def add(a, b):
#       return a + b
#
#   # main.py
#   from mymath import add
#   print(add(2, 3))
#
# A "package" is just a folder containing modules
# (optionally with an __init__.py file).
# ---------------------------------------------------------------------------

# ---------------------------------------------------------------------------
# The `if __name__ == "__main__"` guard
# Runs a block ONLY when the file is executed directly,
# NOT when it's imported. (Like checking require.main === module in Node.)
# ---------------------------------------------------------------------------
def main():
    print("This runs only when you do: python3 08_modules.py")

if __name__ == "__main__":
    main()

# ---------------------------------------------------------------------------
# TRY IT YOURSELF
# ---------------------------------------------------------------------------
# 1. Create a `utils.py` with a `slugify(text)` function and import it.
# 2. Use `collections.Counter` to count word frequencies in a sentence.
