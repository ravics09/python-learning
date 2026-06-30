"""
Lesson 09 — Decorators & Generators (Intermediate/Advanced)
===========================================================

Two powerful, very "Pythonic" features.
"""

import time
from functools import wraps

# ===========================================================================
# PART 1 — DECORATORS
# A decorator is a function that wraps another function to add behaviour.
# (Conceptually similar to higher-order functions / middleware in Express.)
# ===========================================================================

def log_calls(func):
    @wraps(func)                # preserves the original function's name/docs
    def wrapper(*args, **kwargs):
        print(f"-> calling {func.__name__} with {args} {kwargs}")
        result = func(*args, **kwargs)
        print(f"<- {func.__name__} returned {result}")
        return result
    return wrapper

@log_calls                      # syntactic sugar for: add = log_calls(add)
def add(a, b):
    return a + b

add(2, 3)

# A timing decorator — handy for performance checks
def timer(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"{func.__name__} took {elapsed:.6f}s")
        return result
    return wrapper

@timer
def slow_sum(n):
    return sum(range(n))

slow_sum(1_000_000)

# ===========================================================================
# PART 2 — GENERATORS
# Functions that `yield` values lazily, one at a time.
# Memory efficient — you don't build the whole list in memory.
# (Similar to JS generator functions:  function* () { yield ... })
# ===========================================================================

def count_up_to(n):
    i = 1
    while i <= n:
        yield i                 # pause here and return a value
        i += 1

for num in count_up_to(5):
    print(num, end=" ")
print()

# Generators are great for infinite / large streams
def fibonacci():
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b

fib = fibonacci()
print([next(fib) for _ in range(10)])   # first 10 Fibonacci numbers

# Generator expression (lazy comprehension)
squares = (x * x for x in range(10))
print(next(squares))            # 0
print(next(squares))            # 1

# ===========================================================================
# TRY IT YOURSELF
# ===========================================================================
# 1. Write a `@retry(times=3)` decorator that re-runs a failing function.
# 2. Write a generator that yields lines from a (pretend) large log file.
