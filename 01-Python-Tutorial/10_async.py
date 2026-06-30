"""
Lesson 10 — Async Programming (Advanced)
========================================

Python's async/await is very close to JavaScript's — you'll feel at home.

KEY IDEA: async lets you run I/O-bound tasks concurrently
(network calls, DB queries) without blocking.

JS MAP:
  async function f() { await g() }   -> async def f(): await g()
  Promise.all([...])                 -> asyncio.gather(...)
  setTimeout / sleep                 -> asyncio.sleep()

To run an async program you need an event loop:  asyncio.run(main())
"""

import asyncio
import time


# ---------------------------------------------------------------------------
# A simple coroutine
# ---------------------------------------------------------------------------
async def fetch_data(name, delay):
    print(f"  start {name}")
    await asyncio.sleep(delay)          # non-blocking sleep (like awaiting fetch)
    print(f"  done  {name}")
    return f"{name}-result"


# ---------------------------------------------------------------------------
# Running tasks CONCURRENTLY with gather (JS: Promise.all)
# ---------------------------------------------------------------------------
async def main():
    print("Sequential vs concurrent demo\n")

    # Concurrent: all three run at the same time -> total ~2s, not 4s
    start = time.perf_counter()
    results = await asyncio.gather(
        fetch_data("A", 2),
        fetch_data("B", 1),
        fetch_data("C", 1),
    )
    elapsed = time.perf_counter() - start
    print(f"\nResults: {results}")
    print(f"Finished in {elapsed:.2f}s (concurrent)")


# ---------------------------------------------------------------------------
# Creating and awaiting tasks individually
# ---------------------------------------------------------------------------
async def with_tasks():
    task1 = asyncio.create_task(fetch_data("X", 1))
    task2 = asyncio.create_task(fetch_data("Y", 1))
    # do other work here while they run...
    r1 = await task1
    r2 = await task2
    return r1, r2


if __name__ == "__main__":
    # asyncio.run() creates the event loop, runs the coroutine, then closes it
    asyncio.run(main())

# ---------------------------------------------------------------------------
# WHEN TO USE ASYNC
#   ✅ I/O-bound work: HTTP requests, DB queries, file reads, web sockets
#   ❌ CPU-bound work: heavy computation -> use multiprocessing instead
#      (Python has a GIL, so threads don't speed up CPU-bound tasks)
# ---------------------------------------------------------------------------

# ---------------------------------------------------------------------------
# TRY IT YOURSELF
# ---------------------------------------------------------------------------
# 1. Use `aiohttp` to fetch 3 URLs concurrently and print their status codes.
# 2. Convert a sequential loop of API calls into a single asyncio.gather call.
