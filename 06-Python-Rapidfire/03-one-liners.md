# Rapidfire: One-Liners Worth Memorizing 💎

Compact, idiomatic Python you'll use again and again.

```python
# Reverse a string / list
s[::-1]

# Swap two variables
a, b = b, a

# Read a file into a string
text = open("f.txt").read()

# Read non-empty stripped lines
lines = [l.strip() for l in open("f.txt") if l.strip()]

# Flatten a list of lists
flat = [x for row in matrix for x in row]

# Remove duplicates (preserve order)
unique = list(dict.fromkeys(items))

# Count occurrences
from collections import Counter; Counter(items)

# Most common element
Counter(items).most_common(1)[0][0]

# Merge two dicts
merged = {**a, **b}        # or  a | b   (3.9+)

# Invert a dict
{v: k for k, v in d.items()}

# Sort list of dicts by a key
sorted(users, key=lambda u: u["age"])

# Sort dict by value
dict(sorted(d.items(), key=lambda kv: kv[1]))

# Group consecutive duplicates / by key
from itertools import groupby

# Conditional assignment with default
name = data.get("name", "guest")

# Ternary
status = "ok" if code == 200 else "fail"

# Min/max with key
longest = max(words, key=len)

# Sum / any / all
sum(nums); any(flags); all(flags)

# Enumerate with start index
for i, v in enumerate(items, start=1): ...

# Zip into a dict
dict(zip(keys, values))

# Unpack with rest
first, *rest = [1, 2, 3, 4]

# Chained comparison
if 0 < x < 100: ...

# String join / split
"-".join(parts);  csv.split(",")

# Format number with commas
f"{1234567:,}"             # '1,234,567'

# Round to 2 decimals
round(3.14159, 2)

# Pad a number
f"{7:03d}"                 # '007'

# Ranged list
list(range(1, 11))

# Squares dict
{n: n*n for n in range(5)}

# Filter + map in one comprehension
[x*2 for x in nums if x > 0]

# Safe nested get
(data.get("user") or {}).get("email")

# Ternary chain for sign
sign = (x > 0) - (x < 0)   # -1, 0, or 1

# Run as script guard
if __name__ == "__main__": main()

# Time a block
import time; t = time.perf_counter(); ...; print(time.perf_counter() - t)

# JSON round-trip
import json; json.loads(json.dumps(obj))
```
