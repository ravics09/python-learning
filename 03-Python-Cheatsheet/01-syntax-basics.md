# Python Syntax Cheatsheet ⚡

## Variables & Types
```python
x = 5                  # int
y = 3.14               # float
s = "text"             # str
flag = True            # bool
nothing = None         # NoneType
a, b = 1, 2            # multiple assignment
x = y = 0              # chained assignment
```

## Strings
```python
s = "Hello"
s.upper(); s.lower(); s.title()
s.strip(); s.lstrip(); s.rstrip()
s.replace("l", "L")
s.split(",")           # -> list
",".join(["a", "b"])   # -> "a,b"
s.startswith("He"); s.endswith("lo")
s.find("l")            # index or -1
len(s)
s[0]; s[-1]; s[1:4]; s[::-1]   # index / slice / reverse
f"{x} and {y}"         # f-string
"%s is %d" % ("a", 1)  # old style
```

## Lists
```python
lst = [1, 2, 3]
lst.append(4); lst.insert(0, 0)
lst.extend([5, 6])
lst.remove(2); lst.pop(); lst.pop(0)
lst.sort(); lst.sort(reverse=True)
sorted(lst); reversed(lst)
lst.index(3); lst.count(1)
3 in lst
lst[1:3]; lst[::-1]; lst[::2]
len(lst); sum(lst); max(lst); min(lst)
```

## Dicts
```python
d = {"a": 1, "b": 2}
d["c"] = 3
d.get("z", "default")
d.keys(); d.values(); d.items()
d.pop("a"); d.setdefault("x", 0)
{**d1, **d2}           # merge
d1 | d2                # merge (3.9+)
"a" in d
for k, v in d.items(): ...
```

## Sets
```python
s = {1, 2, 3}
s.add(4); s.discard(1)
s | t   # union
s & t   # intersection
s - t   # difference
s ^ t   # symmetric difference
```

## Tuples
```python
t = (1, 2, 3)
x, y, z = t            # unpack
first, *rest = t       # star unpack
```

## Control Flow
```python
if x > 0:
    ...
elif x == 0:
    ...
else:
    ...

val = a if cond else b           # ternary

for i in range(5): ...
for i, v in enumerate(lst): ...
for a, b in zip(l1, l2): ...
while cond: ...
break; continue
```

## Functions
```python
def f(a, b=10, *args, **kwargs):
    return a + b

lambda x: x * 2
f(*args_list, **kwargs_dict)     # unpack on call

def typed(a: int, b: str) -> bool:
    return True
```

## Comprehensions
```python
[x*x for x in range(5)]
[x for x in items if x > 0]
{k: v for k, v in pairs}
{x for x in items}
(x for x in items)               # generator
```

## Classes
```python
class Dog:
    species = "canine"           # class attr
    def __init__(self, name):
        self.name = name         # instance attr
    def bark(self):
        return "Woof"
    def __str__(self):
        return self.name

class Puppy(Dog):
    def __init__(self, name):
        super().__init__(name)
```

## Errors
```python
try:
    ...
except (TypeError, ValueError) as e:
    ...
except Exception as e:
    ...
else:
    ...        # no exception
finally:
    ...        # always
raise ValueError("msg")
```

## Files
```python
with open("f.txt") as f:
    content = f.read()
    lines = f.readlines()
with open("f.txt", "w") as f:
    f.write("text")
```

## Handy built-ins
```python
type(x); isinstance(x, int)
abs(-5); round(3.14159, 2)
map(fn, it); filter(fn, it)
any(it); all(it)
sorted(it, key=..., reverse=...)
zip(a, b); enumerate(it)
range(start, stop, step)
input("prompt")  # reads str
```
