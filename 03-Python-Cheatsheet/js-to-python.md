# JavaScript → Python Translation Cheatsheet 🔁

Your MERN knowledge maps directly. Here's the side-by-side.

## Variables
| JavaScript | Python |
| ---------- | ------ |
| `let x = 5;` | `x = 5` |
| `const PI = 3.14;` | `PI = 3.14` (convention: UPPER = constant) |
| `let s = "hi";` | `s = "hi"` |
| `null` / `undefined` | `None` |
| `true` / `false` | `True` / `False` |

## Logging & strings
| JavaScript | Python |
| ---------- | ------ |
| `console.log(x)` | `print(x)` |
| `` `Hi ${name}` `` | `f"Hi {name}"` |
| `s.toUpperCase()` | `s.upper()` |
| `s.split(",")` | `s.split(",")` |
| `arr.join("-")` | `"-".join(arr)` |
| `s.includes("a")` | `"a" in s` |
| `s.length` | `len(s)` |

## Arrays / Lists
| JavaScript | Python |
| ---------- | ------ |
| `arr.push(x)` | `arr.append(x)` |
| `arr.pop()` | `arr.pop()` |
| `arr.shift()` | `arr.pop(0)` |
| `arr.unshift(x)` | `arr.insert(0, x)` |
| `arr.map(f)` | `[f(x) for x in arr]` or `map(f, arr)` |
| `arr.filter(f)` | `[x for x in arr if f(x)]` |
| `arr.reduce(f, 0)` | `functools.reduce(f, arr, 0)` |
| `arr.includes(x)` | `x in arr` |
| `arr.length` | `len(arr)` |
| `[...a, ...b]` | `[*a, *b]` |
| `arr.slice(1, 3)` | `arr[1:3]` |
| `arr.indexOf(x)` | `arr.index(x)` |
| `arr.sort()` | `arr.sort()` / `sorted(arr)` |
| `arr.reverse()` | `arr[::-1]` / `arr.reverse()` |

## Objects / Dicts
| JavaScript | Python |
| ---------- | ------ |
| `const o = {a: 1}` | `o = {"a": 1}` |
| `o.a` / `o["a"]` | `o["a"]` |
| `o.a ?? "def"` | `o.get("a", "def")` |
| `Object.keys(o)` | `o.keys()` |
| `Object.values(o)` | `o.values()` |
| `Object.entries(o)` | `o.items()` |
| `{...o1, ...o2}` | `{**o1, **o2}` |
| `delete o.a` | `del o["a"]` |
| `"a" in o` | `"a" in o` |

## Functions
| JavaScript | Python |
| ---------- | ------ |
| `function f(a) {}` | `def f(a):` |
| `const f = (a) => a*2` | `f = lambda a: a*2` |
| `function f(...args){}` | `def f(*args):` |
| `f(...arr)` | `f(*arr)` |
| default `f(a=1)` | `def f(a=1):` |

## Control flow
| JavaScript | Python |
| ---------- | ------ |
| `for (const x of arr)` | `for x in arr:` |
| `for (let i=0;i<n;i++)` | `for i in range(n):` |
| `arr.forEach((v,i)=>...)` | `for i, v in enumerate(arr):` |
| `cond ? a : b` | `a if cond else b` |
| `&&` / `\|\|` / `!` | `and` / `or` / `not` |
| `switch` | `match`/`case` (3.10+) |

## Async
| JavaScript | Python |
| ---------- | ------ |
| `async function f(){}` | `async def f():` |
| `await g()` | `await g()` |
| `Promise.all([...])` | `await asyncio.gather(...)` |
| `setTimeout`/sleep | `await asyncio.sleep(s)` |

## JSON
| JavaScript | Python |
| ---------- | ------ |
| `JSON.stringify(o)` | `json.dumps(o)` |
| `JSON.parse(s)` | `json.loads(s)` |

## Modules
| JavaScript | Python |
| ---------- | ------ |
| `import x from "m"` | `import m` (use `m.x`) |
| `import {a} from "m"` | `from m import a` |
| `export ...` | (everything is importable) |

## Tooling
| JavaScript | Python |
| ---------- | ------ |
| `npm install` | `pip install` |
| `package.json` | `requirements.txt` / `pyproject.toml` |
| `node_modules` | `.venv` (virtual environment) |
| `node app.js` | `python3 app.py` |
| `npm run dev` (Express) | `uvicorn main:app --reload` (FastAPI) |
