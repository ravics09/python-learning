# 🟡 Intermediate Python Interview Questions

### 1. What are `*args` and `**kwargs`?
- `*args` collects extra **positional** arguments into a tuple.
- `**kwargs` collects extra **keyword** arguments into a dict.
*(Like JS rest params, but split into positional vs named.)*

### 2. What is a list/dict/set comprehension?
A concise way to build collections:
```python
[x*x for x in range(5) if x % 2 == 0]   # list
{k: v for k, v in pairs}                # dict
{x for x in items}                      # set
```

### 3. What is the difference between a shallow copy and a deep copy?
- Shallow (`copy.copy` / `list[:]`) copies the outer object but shares nested objects.
- Deep (`copy.deepcopy`) recursively copies everything.

### 4. Explain Python's scope rules (LEGB).
Lookup order: **L**ocal → **E**nclosing → **G**lobal → **B**uilt-in. Use `global` or `nonlocal` to rebind outer names.

### 5. What is the difference between a function and a method?
A function is standalone; a method is a function bound to an object/class and receives `self` (or `cls`) automatically.

### 6. What are `@staticmethod`, `@classmethod`, and instance methods?
- Instance method: takes `self`, accesses instance state.
- `@classmethod`: takes `cls`, accesses class state (often used as alternative constructors).
- `@staticmethod`: takes neither; just a namespaced function.

### 7. What is a decorator?
A callable that takes a function and returns a modified function — used to add behavior (logging, timing, auth) without changing the original. *(Conceptually like Express middleware.)*

### 8. What is the purpose of `if __name__ == "__main__":`?
Code under it runs only when the file is executed directly, not when imported. *(Like `require.main === module` in Node.)*

### 9. How does Python's `for` loop differ from JavaScript's?
Python's `for` iterates directly over items of an iterable (like `for...of`). There is no C-style `for(i=0;...)`; use `range()` or `enumerate()`.

### 10. What is the difference between `sort()` and `sorted()`?
- `list.sort()` sorts in place, returns `None`.
- `sorted(iterable)` returns a new sorted list and works on any iterable.

### 11. What are generators and the `yield` keyword?
Generators produce values lazily one at a time using `yield`, saving memory. Calling the function returns a generator object; iteration drives execution.

### 12. What is the difference between `is` and `==` for caching small ints?
CPython caches small integers (−5 to 256), so `a is b` may be `True` for those — but you should still use `==` for value comparison.

### 13. How do you merge two dictionaries?
```python
merged = {**d1, **d2}     # spread (3.5+)
merged = d1 | d2          # union operator (3.9+)
```

### 14. What is the Global Interpreter Lock (GIL) — brief version?
A mutex that allows only one thread to execute Python bytecode at a time. It limits CPU-bound multithreading; use `multiprocessing` for parallel CPU work. *(More in advanced.)*

### 15. What are context managers and the `with` statement?
They manage setup/teardown (e.g., opening/closing files) automatically:
```python
with open("file.txt") as f:
    data = f.read()
# file auto-closed even on error
```
Custom ones implement `__enter__` / `__exit__`.

### 16. What is the difference between `@property` and a regular attribute?
`@property` lets a method be accessed like an attribute, enabling computed/validated values without changing the call site. *(Like JS getters.)*

### 17. How do default mutable arguments cause bugs?
```python
def add(item, bucket=[]):   # ❌ same list reused across calls!
    bucket.append(item); return bucket
```
Fix: use `bucket=None` then `bucket = bucket or []` inside.

### 18. What does `enumerate()` and `zip()` do?
- `enumerate(iter)` yields `(index, value)` pairs.
- `zip(a, b)` pairs elements from multiple iterables.

### 19. How do you read/write JSON?
```python
import json
json.dumps(obj)   # -> string  (JSON.stringify)
json.loads(text)  # -> object  (JSON.parse)
```

### 20. What is the difference between modules and packages?
A module is a single `.py` file; a package is a directory of modules (historically with `__init__.py`).
