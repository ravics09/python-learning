"""
Lesson 02 — Data Structures
===========================

The four core built-in collections: list, tuple, dict, set.

JS MAP:
  Array   -> list
  Object  -> dict
  Map/Set -> set
  (tuple has no direct JS equivalent — it's an immutable list)
"""

# ---------------------------------------------------------------------------
# LIST  — ordered, mutable (JS array)
# ---------------------------------------------------------------------------
fruits = ["apple", "banana", "cherry"]
fruits.append("mango")          # push
fruits.insert(0, "kiwi")        # insert at index
fruits.remove("banana")         # remove by value
print(fruits)
print(fruits[1:3])              # slicing
print("apple" in fruits)        # membership test -> True

# Common operations
nums = [5, 2, 9, 1]
nums.sort()                     # in-place sort -> [1, 2, 5, 9]
print(sorted(nums, reverse=True))   # returns a new sorted list
print(max(nums), min(nums), sum(nums))

# ---------------------------------------------------------------------------
# TUPLE — ordered, IMMUTABLE
# ---------------------------------------------------------------------------
point = (10, 20)
x, y = point                    # unpacking (JS: destructuring)
print(x, y)
# point[0] = 99                 # ❌ TypeError — tuples can't change

# ---------------------------------------------------------------------------
# DICT — key/value pairs (JS object / Map)
# ---------------------------------------------------------------------------
user = {
    "name": "Ravi",
    "stack": "MERN",
    "years": 5,
}
print(user["name"])             # access by key
print(user.get("email", "N/A")) # safe access with default
user["learning"] = "Python"     # add / update
del user["years"]               # delete a key

for key, value in user.items(): # iterate
    print(f"{key} = {value}")

print(list(user.keys()))        # Object.keys()
print(list(user.values()))      # Object.values()

# ---------------------------------------------------------------------------
# SET — unique, unordered
# ---------------------------------------------------------------------------
a = {1, 2, 3, 3, 2}             # duplicates removed -> {1, 2, 3}
b = {3, 4, 5}
print(a | b)                    # union        -> {1,2,3,4,5}
print(a & b)                    # intersection -> {3}
print(a - b)                    # difference   -> {1,2}

# ---------------------------------------------------------------------------
# TRY IT YOURSELF
# ---------------------------------------------------------------------------
# 1. Build a dict describing a movie (title, year, genres as a list).
# 2. Add a new key, then loop and print every key/value pair.
# 3. Given two lists of tags, find the tags they share using sets.
