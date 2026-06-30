# 🟢 Basic Python Interview Questions

> Tip for MERN devs: many of these have a JS analogue noted in *italics*.

### 1. Is Python statically or dynamically typed?
Dynamically typed — types are checked at runtime and variables can be reassigned to different types. *(Same as JavaScript.)*

### 2. What are Python's main built-in data types?
- Numeric: `int`, `float`, `complex`
- Sequence: `str`, `list`, `tuple`, `range`
- Mapping: `dict`
- Set: `set`, `frozenset`
- Boolean: `bool`
- None type: `NoneType`

### 3. Difference between a list and a tuple?
- **List** `[]` — mutable, can grow/shrink. *(JS array)*
- **Tuple** `()` — immutable, fixed once created. Slightly faster and hashable (can be a dict key).

### 4. What is the difference between `==` and `is`?
- `==` compares **values** (equality).
- `is` compares **identity** (same object in memory).
```python
a = [1, 2]; b = [1, 2]
a == b   # True  (same values)
a is b   # False (different objects)
```

### 5. How do you swap two variables?
```python
a, b = b, a   # tuple unpacking, no temp variable needed
```

### 6. What is the difference between `/` and `//`?
- `/` true division → always returns a `float` (`7/2 == 3.5`)
- `//` floor division → rounds down (`7//2 == 3`)

### 7. What is `None`?
A special singleton representing "no value". *(Like `null` in JS.)* Compare with `is None`, never `== None`.

### 8. What are f-strings?
String interpolation introduced in Python 3.6. *(Like JS template literals.)*
```python
name = "Ravi"
f"Hello {name}, {2+2=}"   # supports expressions and =debugging
```

### 9. How does Python handle indentation?
Indentation (not braces) defines code blocks. The standard is **4 spaces**. Inconsistent indentation raises `IndentationError`.

### 10. What is a dictionary and how do you iterate it?
A key/value mapping. *(JS object.)*
```python
d = {"a": 1, "b": 2}
for key, value in d.items():
    print(key, value)
```

### 11. What does `range()` do?
Generates a lazy sequence of integers: `range(start, stop, step)`. `stop` is exclusive.

### 12. How do you handle exceptions?
```python
try:
    risky()
except ValueError as e:
    handle(e)
finally:
    cleanup()
```

### 13. What is the difference between `append()` and `extend()`?
- `append(x)` adds `x` as a single element.
- `extend(iterable)` adds each element of the iterable.
```python
a = [1, 2]
a.append([3, 4])   # [1, 2, [3, 4]]
a.extend([5, 6])   # [1, 2, [3, 4], 5, 6]
```

### 14. How do you remove duplicates from a list?
```python
unique = list(set(my_list))      # order not preserved
unique = list(dict.fromkeys(my_list))  # order preserved
```

### 15. What is `pip` and a virtual environment?
- `pip` is Python's package installer *(like npm)*.
- A virtual environment isolates project dependencies *(like a per-project node_modules)*: `python3 -m venv .venv`.

### 16. What is the difference between `print()` and `return`?
`print()` outputs to the console; `return` sends a value back from a function to the caller.

### 17. What are mutable vs immutable types?
- Mutable: `list`, `dict`, `set` — can change in place.
- Immutable: `int`, `float`, `str`, `tuple`, `frozenset` — cannot change; operations create new objects.

### 18. How do you write a comment / docstring?
```python
# single line comment
"""This is a docstring — documents a module, function, or class."""
```

### 19. What does `len()` work on?
Any sized object: `str`, `list`, `tuple`, `dict`, `set`, and custom objects implementing `__len__`.

### 20. How do you convert types?
`int("5")`, `str(5)`, `float("3.14")`, `list("abc") -> ['a','b','c']`.
