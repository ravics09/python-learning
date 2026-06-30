"""
Lesson 01 — Python Basics
=========================

Variables, data types, basic I/O, and operators.

JS NOTE: In JavaScript you write `let name = "Ravi"`.
In Python there is NO keyword — you just write `name = "Ravi"`.
Python figures out the type at runtime (dynamically typed, like JS).
"""

# ---------------------------------------------------------------------------
# 1. Variables & basic types
# ---------------------------------------------------------------------------
name = "Ravi"          # str   (JS: string)
age = 30               # int   (JS: number)
height = 5.9           # float (JS: number)
is_developer = True    # bool  (JS: true / false  -> Python uses True / False)
nothing = None         # None  (JS: null / undefined)

# f-strings: the cleanest way to format (JS: template literals `${}`)
print(f"{name} is {age} years old and {height} ft tall.")

# Check a type at runtime
print(type(age))       # <class 'int'>

# ---------------------------------------------------------------------------
# 2. Operators
# ---------------------------------------------------------------------------
a, b = 10, 3           # multiple assignment in one line
print(a + b)           # 13
print(a / b)           # 3.333...  (true division -> always float)
print(a // b)          # 3         (floor division)
print(a % b)           # 1         (modulo)
print(a ** b)          # 1000      (exponent -> JS: a ** b too)

# ---------------------------------------------------------------------------
# 3. Strings (immutable, lots of helpers)
# ---------------------------------------------------------------------------
text = "Hello, Python"
print(text.upper())            # HELLO, PYTHON
print(text.lower())            # hello, python
print(text.replace("Python", "World"))
print(text.split(","))         # ['Hello', ' Python']
print(len(text))               # 13
print(text[0])                 # H   (indexing)
print(text[-1])                # n   (negative index = from the end)
print(text[0:5])               # Hello  (slicing -> text[start:end])

# ---------------------------------------------------------------------------
# 4. Type conversion (casting)
# ---------------------------------------------------------------------------
num_str = "42"
print(int(num_str) + 8)        # 50   (JS: parseInt)
print(str(age) + " years")     # "30 years"
print(float("3.14"))           # 3.14

# ---------------------------------------------------------------------------
# 5. Getting input (commented out so the script runs non-interactively)
# ---------------------------------------------------------------------------
# user = input("What's your name? ")   # always returns a str
# print(f"Hi {user}!")

# ---------------------------------------------------------------------------
# TRY IT YOURSELF
# ---------------------------------------------------------------------------
# 1. Create variables for your favourite language and years of experience.
# 2. Print them using an f-string.
# 3. Convert the string "100" to an int and multiply it by 2.
