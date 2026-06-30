# 🔴 Advanced Python Interview Questions

### 1. Explain the Global Interpreter Lock (GIL) in depth.
The GIL is a mutex in CPython that permits only one thread to execute Python bytecode at once. Consequences:
- **CPU-bound** multithreading sees no speedup → use `multiprocessing` (separate processes, separate interpreters) or native extensions.
- **I/O-bound** work still benefits from threads/async because the GIL is released during I/O waits.
Note: Python 3.13 introduced an experimental free-threaded (no-GIL) build.

### 2. How is memory managed in Python?
- Reference counting is the primary mechanism — objects are freed when their refcount hits zero.
- A cyclic **garbage collector** (`gc` module) handles reference cycles.
- Memory is managed via private heaps and object-specific allocators (pymalloc).

### 3. What is the difference between threading, multiprocessing, and asyncio?
- **threading** — concurrency for I/O-bound tasks; limited by GIL for CPU work.
- **multiprocessing** — true parallelism via separate processes; best for CPU-bound work.
- **asyncio** — single-threaded cooperative concurrency for high-volume I/O using `async`/`await`.

### 4. How do `async`/`await` and the event loop work?
`async def` defines a coroutine; `await` yields control back to the event loop while waiting on I/O, letting other coroutines run. `asyncio.run(main())` drives the loop. *(Conceptually similar to the JS event loop and Promises.)*

### 5. Explain decorators with arguments.
A decorator factory: a function returning a decorator.
```python
def retry(times):
    def decorator(func):
        def wrapper(*a, **k):
            for _ in range(times):
                try: return func(*a, **k)
                except Exception: continue
        return wrapper
    return decorator

@retry(times=3)
def flaky(): ...
```

### 6. What are metaclasses?
The "class of a class". `type` is the default metaclass. Metaclasses customize class creation (e.g., enforcing patterns, auto-registration). Rarely needed — "if you wonder whether you need them, you don't."

### 7. What are `__slots__` and why use them?
Defining `__slots__ = ("x", "y")` prevents creation of a per-instance `__dict__`, reducing memory and speeding attribute access — useful for many small objects.

### 8. Explain the descriptor protocol.
Objects implementing `__get__`/`__set__`/`__delete__` control attribute access. Powers `@property`, methods, `classmethod`, and ORMs.

### 9. What is duck typing?
"If it walks like a duck and quacks like a duck…" — Python cares about whether an object supports the needed methods/behavior, not its explicit type.

### 10. Difference between `__str__` and `__repr__`?
- `__str__` → human-readable (used by `print`/`str`).
- `__repr__` → unambiguous, ideally reproducible (used in the REPL/debugging). Implement `__repr__` at minimum.

### 11. What are iterators vs iterables?
- An **iterable** implements `__iter__` (returns an iterator).
- An **iterator** implements `__next__` (returns next value, raises `StopIteration`).
A `for` loop calls `iter()` then repeatedly `next()`.

### 12. How does `functools.lru_cache` work?
A decorator that memoizes function results based on arguments, bounded by `maxsize`. Great for expensive pure functions.

### 13. What is monkey patching?
Dynamically modifying/replacing attributes or methods at runtime. Powerful for testing/patching but risky for maintainability.

### 14. Explain the difference between `copy` semantics and assignment.
Assignment (`b = a`) binds a new name to the **same** object. Mutating through either name affects both. Use `copy`/`deepcopy` for independent objects.

### 15. What are abstract base classes (ABCs)?
Via the `abc` module, you define interfaces with `@abstractmethod`; subclasses must implement them or instantiation fails.

### 16. How do you profile and optimize Python code?
Use `cProfile`/`timeit` to measure, then optimize hot paths: better algorithms/data structures, built-ins (implemented in C), caching, vectorization (NumPy), or moving CPU work to multiprocessing/native code.

### 17. What is the difference between `@dataclass` and `NamedTuple` and `TypedDict`?
- `@dataclass` — mutable (by default) class with auto `__init__`/`__repr__`/`__eq__`.
- `NamedTuple` — immutable, tuple-based, lightweight.
- `TypedDict` — a dict with typed keys (static typing only, no runtime enforcement).

### 18. What are positional-only and keyword-only parameters?
```python
def f(pos_only, /, normal, *, kw_only):
    ...
```
`/` marks the end of positional-only; `*` marks the start of keyword-only.

### 19. How does Python's import system / module caching work?
Imported modules are cached in `sys.modules`; re-importing returns the cached module. `importlib.reload` forces a reload.

### 20. What is the walrus operator `:=`?
Assignment expression (3.8+) that assigns and returns a value within an expression:
```python
while (line := f.readline()):
    process(line)
```
