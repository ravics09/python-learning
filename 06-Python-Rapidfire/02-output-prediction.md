# Rapidfire: Predict the Output 🧩

Read the snippet, predict what prints, then reveal. These expose common Python gotchas.

---

**1.**
```python
print(2 ** 3 ** 2)
```
<details><summary>Answer</summary>

`512` — `**` is right-associative: `2 ** (3 ** 2)` = `2 ** 9`.
</details>

**2.**
```python
print(0.1 + 0.2 == 0.3)
```
<details><summary>Answer</summary>

`False` — floating-point rounding. `0.1 + 0.2` is `0.30000000000000004`.
</details>

**3.**
```python
print([1, 2, 3][::-1])
```
<details><summary>Answer</summary>

`[3, 2, 1]` — slice with step −1 reverses.
</details>

**4.**
```python
a = [1, 2, 3]
b = a
b.append(4)
print(a)
```
<details><summary>Answer</summary>

`[1, 2, 3, 4]` — `b = a` binds the same list object (no copy).
</details>

**5.**
```python
print(bool([]), bool([0]), bool(""), bool("0"))
```
<details><summary>Answer</summary>

`False True False True` — empty containers/strings are falsy; non-empty are truthy.
</details>

**6.**
```python
print("ab" * 3)
```
<details><summary>Answer</summary>

`ababab` — string repetition with `*`.
</details>

**7.**
```python
def f(x, lst=[]):
    lst.append(x)
    return lst
print(f(1)); print(f(2))
```
<details><summary>Answer</summary>

`[1]` then `[1, 2]` — the default list is created once and shared across calls. Classic mutable-default bug.
</details>

**8.**
```python
print(3 / 2, 3 // 2, 3 % 2)
```
<details><summary>Answer</summary>

`1.5 1 1` — true division, floor division, modulo.
</details>

**9.**
```python
print(list(range(0, 10, 3)))
```
<details><summary>Answer</summary>

`[0, 3, 6, 9]` — start, stop (exclusive), step.
</details>

**10.**
```python
x = "5"
print(x * 2)
```
<details><summary>Answer</summary>

`55` — `x` is a string, so `* 2` repeats it (not `10`).
</details>

**11.**
```python
print({1, 2, 2, 3, 3, 3})
```
<details><summary>Answer</summary>

`{1, 2, 3}` — sets drop duplicates.
</details>

**12.**
```python
print(1 == 1.0, 1 is 1.0)
```
<details><summary>Answer</summary>

`True False` — equal in value, different objects/types.
</details>

**13.**
```python
print("Hello"[1:4])
```
<details><summary>Answer</summary>

`ell` — slice indices 1,2,3.
</details>

**14.**
```python
nums = [1, 2, 3, 4]
print([n for n in nums if n % 2 == 0])
```
<details><summary>Answer</summary>

`[2, 4]` — filter to even numbers.
</details>

**15.**
```python
print(type([]) , type({}), type(()))
```
<details><summary>Answer</summary>

`<class 'list'> <class 'dict'> <class 'tuple'>`
</details>
