"""
Lesson 06 — Object-Oriented Programming
=======================================

Classes, instances, inheritance, and "dunder" (double-underscore) methods.

JS NOTE: Modern JS has `class` too, so this will feel familiar.
The big differences:
  - `self` is explicit (JS uses implicit `this`)
  - The constructor is `__init__`
  - No `new` keyword — you just call the class: User("Ravi")
"""

# ---------------------------------------------------------------------------
# A basic class
# ---------------------------------------------------------------------------
class User:
    # class attribute (shared by all instances)
    platform = "python-learning"

    # constructor — `self` is the instance (like `this`)
    def __init__(self, name, role="user"):
        self.name = name        # instance attributes
        self.role = role

    # instance method
    def greet(self):
        return f"Hi, I'm {self.name} ({self.role})"

    # __str__ controls what print() shows (JS: toString())
    def __str__(self):
        return f"User(name={self.name}, role={self.role})"


u = User("Ravi", "admin")       # no `new` keyword
print(u.greet())
print(u)                        # uses __str__
print(User.platform)

# ---------------------------------------------------------------------------
# Inheritance
# ---------------------------------------------------------------------------
class Admin(User):
    def __init__(self, name, level):
        super().__init__(name, role="admin")   # call parent constructor
        self.level = level

    def ban_user(self, other):
        return f"{self.name} banned {other.name}"


admin = Admin("Asha", level=5)
print(admin.greet())            # inherited method
print(admin.ban_user(u))

# ---------------------------------------------------------------------------
# Properties — computed attributes (JS: get/set)
# ---------------------------------------------------------------------------
class Circle:
    def __init__(self, radius):
        self.radius = radius

    @property
    def area(self):
        return 3.14159 * self.radius ** 2


c = Circle(5)
print(c.area)                   # accessed like an attribute, not c.area()

# ---------------------------------------------------------------------------
# Common dunder methods
#   __init__  -> constructor
#   __str__   -> str()/print()
#   __repr__  -> debug representation
#   __len__   -> len(obj)
#   __eq__    -> obj1 == obj2
# ---------------------------------------------------------------------------
class Playlist:
    def __init__(self, songs):
        self.songs = songs

    def __len__(self):
        return len(self.songs)


pl = Playlist(["song1", "song2", "song3"])
print(len(pl))                  # 3 -> calls __len__

# ---------------------------------------------------------------------------
# Dataclasses — auto-generate __init__, __repr__, __eq__ (Python 3.7+)
# Great for simple data containers (like a TS interface + class).
# ---------------------------------------------------------------------------
from dataclasses import dataclass

@dataclass
class Point:
    x: int
    y: int

p1 = Point(1, 2)
p2 = Point(1, 2)
print(p1)                       # Point(x=1, y=2)  (free __repr__)
print(p1 == p2)                 # True             (free __eq__)

# ---------------------------------------------------------------------------
# TRY IT YOURSELF
# ---------------------------------------------------------------------------
# 1. Create a `BankAccount` class with deposit/withdraw and a balance check.
# 2. Subclass it as `SavingsAccount` that adds interest.
# 3. Use @dataclass to model a `Product(name, price, in_stock)`.
