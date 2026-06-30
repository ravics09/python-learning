"""
Lesson 05 — Comprehensions
==========================

Comprehensions are Python's superpower for building collections concisely.
Think of them as a compact `.map()` / `.filter()` combined.
"""

# ---------------------------------------------------------------------------
# List comprehension:  [expression for item in iterable if condition]
# ---------------------------------------------------------------------------
# JS:  [1,2,3,4,5].map(n => n * n)
squares = [n * n for n in range(1, 6)]
print(squares)                  # [1, 4, 9, 16, 25]

# With a filter (JS: .filter().map())
even_squares = [n * n for n in range(1, 11) if n % 2 == 0]
print(even_squares)             # [4, 16, 36, 64, 100]

# Transform strings
names = ["ravi", "asha", "kiran"]
caps = [name.capitalize() for name in names]
print(caps)                     # ['Ravi', 'Asha', 'Kiran']

# ---------------------------------------------------------------------------
# Dict comprehension
# ---------------------------------------------------------------------------
# Build {number: square}
square_map = {n: n * n for n in range(1, 6)}
print(square_map)               # {1: 1, 2: 4, ...}

# Invert a dict
original = {"a": 1, "b": 2}
inverted = {v: k for k, v in original.items()}
print(inverted)                 # {1: 'a', 2: 'b'}

# ---------------------------------------------------------------------------
# Set comprehension
# ---------------------------------------------------------------------------
lengths = {len(name) for name in names}
print(lengths)                  # unique lengths

# ---------------------------------------------------------------------------
# Nested comprehension — flatten a matrix
# ---------------------------------------------------------------------------
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flat = [num for row in matrix for num in row]
print(flat)                     # [1,2,3,4,5,6,7,8,9]

# ---------------------------------------------------------------------------
# Generator expression — like a comprehension but LAZY (memory efficient)
# Uses ( ) instead of [ ]
# ---------------------------------------------------------------------------
big_sum = sum(n for n in range(1_000_000))
print(big_sum)

# ---------------------------------------------------------------------------
# TRY IT YOURSELF
# ---------------------------------------------------------------------------
# 1. From a list of words, build a list of words longer than 4 chars.
# 2. From a list of dicts (users), build {name: email} using a comprehension.
# 3. Flatten [[1,2],[3,4]] into [1,2,3,4].
