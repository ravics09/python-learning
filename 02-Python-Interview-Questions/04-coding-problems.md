# 💻 Common Coding Problems in Python

Try each yourself first, then check the solution. These appear frequently in interviews.

---

### 1. Reverse a string
```python
def reverse(s: str) -> str:
    return s[::-1]
```

### 2. Check if a string is a palindrome
```python
def is_palindrome(s: str) -> bool:
    s = s.lower().replace(" ", "")
    return s == s[::-1]
```

### 3. FizzBuzz
```python
for n in range(1, 101):
    if n % 15 == 0:   print("FizzBuzz")
    elif n % 3 == 0:  print("Fizz")
    elif n % 5 == 0:  print("Buzz")
    else:             print(n)
```

### 4. Count word frequency
```python
from collections import Counter
def word_freq(text: str) -> dict:
    return dict(Counter(text.lower().split()))
```

### 5. Find duplicates in a list
```python
def find_duplicates(items: list) -> list:
    seen, dups = set(), set()
    for x in items:
        if x in seen:
            dups.add(x)
        seen.add(x)
    return list(dups)
```

### 6. Two Sum (return indices that add up to target)
```python
def two_sum(nums: list[int], target: int) -> list[int]:
    seen = {}                      # value -> index
    for i, n in enumerate(nums):
        if target - n in seen:
            return [seen[target - n], i]
        seen[n] = i
    return []
```

### 7. Fibonacci (memoized)
```python
from functools import lru_cache

@lru_cache(maxsize=None)
def fib(n: int) -> int:
    return n if n < 2 else fib(n - 1) + fib(n - 2)
```

### 8. Check if two strings are anagrams
```python
def is_anagram(a: str, b: str) -> bool:
    return sorted(a) == sorted(b)
```

### 9. Find the maximum subarray sum (Kadane's algorithm)
```python
def max_subarray(nums: list[int]) -> int:
    best = current = nums[0]
    for n in nums[1:]:
        current = max(n, current + n)
        best = max(best, current)
    return best
```

### 10. Flatten a nested list
```python
def flatten(lst):
    result = []
    for item in lst:
        if isinstance(item, list):
            result.extend(flatten(item))
        else:
            result.append(item)
    return result
```

### 11. Find the first non-repeating character
```python
from collections import Counter
def first_unique(s: str) -> str | None:
    counts = Counter(s)
    for ch in s:
        if counts[ch] == 1:
            return ch
    return None
```

### 12. Merge two sorted lists
```python
def merge_sorted(a: list, b: list) -> list:
    result, i, j = [], 0, 0
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            result.append(a[i]); i += 1
        else:
            result.append(b[j]); j += 1
    result.extend(a[i:]); result.extend(b[j:])
    return result
```

### 13. Binary search
```python
def binary_search(arr: list[int], target: int) -> int:
    lo, hi = 0, len(arr) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if arr[mid] == target: return mid
        if arr[mid] < target:  lo = mid + 1
        else:                  hi = mid - 1
    return -1
```

### 14. Group anagrams together
```python
from collections import defaultdict
def group_anagrams(words: list[str]) -> list[list[str]]:
    groups = defaultdict(list)
    for w in words:
        groups["".join(sorted(w))].append(w)
    return list(groups.values())
```

### 15. Find missing number in 0..n
```python
def missing_number(nums: list[int]) -> int:
    n = len(nums)
    return n * (n + 1) // 2 - sum(nums)
```
