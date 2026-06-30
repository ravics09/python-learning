"""
Lesson 03 — Control Flow & Loops
================================

if / elif / else, for, while, and the things that surprise JS devs.

KEY DIFFERENCE FROM JS: Python has NO curly braces { }.
Blocks are defined by INDENTATION (4 spaces is the standard).
A colon `:` starts a block.
"""

# ---------------------------------------------------------------------------
# if / elif / else   (JS: if / else if / else)
# ---------------------------------------------------------------------------
score = 82

if score >= 90:
    grade = "A"
elif score >= 75:
    grade = "B"
elif score >= 60:
    grade = "C"
else:
    grade = "F"

print(f"Grade: {grade}")

# Ternary expression (JS: cond ? a : b)
status = "pass" if score >= 60 else "fail"
print(status)

# ---------------------------------------------------------------------------
# Truthiness — empty collections, 0, "", None are all "falsy"
# ---------------------------------------------------------------------------
items = []
if not items:
    print("List is empty")

# ---------------------------------------------------------------------------
# for loops — Python's for is a "for...of" over an iterable
# ---------------------------------------------------------------------------
for fruit in ["apple", "banana", "cherry"]:
    print(fruit)

# range() generates numbers (JS: for(let i=0; i<5; i++))
for i in range(5):              # 0,1,2,3,4
    print(i, end=" ")
print()

for i in range(2, 10, 2):       # start, stop, step -> 2,4,6,8
    print(i, end=" ")
print()

# enumerate() gives index + value (JS: array.entries())
for index, fruit in enumerate(["a", "b", "c"]):
    print(index, fruit)

# zip() iterates two lists together
names = ["Ravi", "Asha"]
ages = [30, 28]
for n, a in zip(names, ages):
    print(f"{n} is {a}")

# ---------------------------------------------------------------------------
# while loop
# ---------------------------------------------------------------------------
count = 3
while count > 0:
    print(f"Countdown: {count}")
    count -= 1                  # Python has NO ++ or -- operators!

# break / continue work like JS
for n in range(10):
    if n == 3:
        continue                # skip 3
    if n == 6:
        break                   # stop at 6
    print(n, end=" ")
print()

# for...else: the else runs if the loop finished WITHOUT a break (unique!)
for n in [1, 2, 3]:
    if n == 99:
        break
else:
    print("Loop completed without break")

# ---------------------------------------------------------------------------
# TRY IT YOURSELF
# ---------------------------------------------------------------------------
# 1. Loop 1..100 and print "Fizz" for multiples of 3, "Buzz" for 5,
#    "FizzBuzz" for both, else the number.  (Classic interview question!)
