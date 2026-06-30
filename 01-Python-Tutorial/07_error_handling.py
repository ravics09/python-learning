"""
Lesson 07 — Error Handling
==========================

try / except / else / finally and raising your own exceptions.

JS MAP:
  try { } catch (e) { } finally { }
  ->
  try: ... except SomeError as e: ... finally: ...
"""

# ---------------------------------------------------------------------------
# Basic try / except
# ---------------------------------------------------------------------------
try:
    result = 10 / 0
except ZeroDivisionError as e:
    print(f"Caught error: {e}")

# ---------------------------------------------------------------------------
# Catching specific exceptions (preferred over a bare `except`)
# ---------------------------------------------------------------------------
def parse_int(value):
    try:
        return int(value)
    except ValueError:
        print(f"'{value}' is not a valid integer")
        return None

print(parse_int("42"))          # 42
print(parse_int("abc"))         # None

# ---------------------------------------------------------------------------
# Multiple excepts + else + finally
#   else   -> runs only if NO exception happened
#   finally -> always runs (cleanup)
# ---------------------------------------------------------------------------
def read_value(data, key):
    try:
        value = data[key]
    except KeyError:
        print(f"Key '{key}' not found")
    except TypeError:
        print("data is not subscriptable")
    else:
        print(f"Found: {value}")
    finally:
        print("Lookup attempt finished")

read_value({"a": 1}, "a")
read_value({"a": 1}, "z")

# ---------------------------------------------------------------------------
# Raising exceptions
# ---------------------------------------------------------------------------
def withdraw(balance, amount):
    if amount > balance:
        raise ValueError("Insufficient funds")
    return balance - amount

try:
    withdraw(100, 500)
except ValueError as e:
    print(f"Transaction failed: {e}")

# ---------------------------------------------------------------------------
# Custom exception classes
# ---------------------------------------------------------------------------
class AuthError(Exception):
    """Raised when authentication fails."""
    pass

def login(token):
    if token != "secret":
        raise AuthError("Invalid token")
    return "Logged in"

try:
    login("wrong")
except AuthError as e:
    print(f"Auth failed: {e}")

# ---------------------------------------------------------------------------
# TRY IT YOURSELF
# ---------------------------------------------------------------------------
# 1. Write a function that opens a file and handles FileNotFoundError.
# 2. Create a custom `ValidationError` and raise it for bad input.
