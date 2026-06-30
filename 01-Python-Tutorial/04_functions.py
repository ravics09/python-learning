"""
Lesson 04 — Functions, Arguments & Scope
=========================================

Defining functions, default args, *args/**kwargs, lambdas, and scope.
"""

# ---------------------------------------------------------------------------
# Basic function   (JS: function greet(name) { return ... })
# ---------------------------------------------------------------------------
def greet(name):
    return f"Hello, {name}!"

print(greet("Ravi"))

# ---------------------------------------------------------------------------
# Default arguments
# ---------------------------------------------------------------------------
def power(base, exp=2):
    return base ** exp

print(power(5))        # 25  (exp defaults to 2)
print(power(5, 3))     # 125

# ---------------------------------------------------------------------------
# Keyword arguments — call by name, order doesn't matter
# ---------------------------------------------------------------------------
def create_user(name, role="user", active=True):
    return {"name": name, "role": role, "active": active}

print(create_user("Ravi", active=False, role="admin"))

# ---------------------------------------------------------------------------
# *args  -> collects extra positional args into a tuple
# **kwargs -> collects extra keyword args into a dict
# (JS: rest params ...args  and  spread)
# ---------------------------------------------------------------------------
def total(*args):
    return sum(args)

print(total(1, 2, 3, 4))        # 10

def describe(**kwargs):
    for k, v in kwargs.items():
        print(f"{k}: {v}")

describe(name="Ravi", stack="MERN")

# Unpacking when calling (JS spread)
nums = [1, 2, 3]
print(total(*nums))             # spread list into args

# ---------------------------------------------------------------------------
# Lambda — small anonymous function (JS: arrow function)
# ---------------------------------------------------------------------------
square = lambda x: x * x
print(square(6))                # 36

# Lambdas shine with map/filter/sorted
nums = [1, 2, 3, 4, 5, 6]
evens = list(filter(lambda n: n % 2 == 0, nums))
doubled = list(map(lambda n: n * 2, nums))
print(evens, doubled)

people = [{"name": "A", "age": 30}, {"name": "B", "age": 25}]
print(sorted(people, key=lambda p: p["age"]))   # sort by age

# ---------------------------------------------------------------------------
# Type hints (optional but great — like TypeScript signatures)
# ---------------------------------------------------------------------------
def add(a: int, b: int) -> int:
    return a + b

print(add(2, 3))

# ---------------------------------------------------------------------------
# Scope: use `global` to modify a module-level variable inside a function
# ---------------------------------------------------------------------------
counter = 0

def increment():
    global counter
    counter += 1

increment()
print(counter)                  # 1

# ---------------------------------------------------------------------------
# TRY IT YOURSELF
# ---------------------------------------------------------------------------
# 1. Write a function that accepts any number of numbers and returns the avg.
# 2. Write a `build_url(base, **params)` that appends ?key=value pairs.
