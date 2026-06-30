# pip, venv & Dependencies Cheatsheet 📦

For MERN devs: this is the Python equivalent of `npm` + `node_modules` + `package.json`.

## Virtual Environments (isolate per-project deps)
```bash
python3 -m venv .venv            # create (like an empty node_modules)
source .venv/bin/activate        # activate (macOS/Linux)
.venv\Scripts\activate           # activate (Windows)
deactivate                       # leave the venv
```
> Always activate the venv before installing packages, so deps don't go global.

## pip — the package manager (npm equivalent)
```bash
pip install requests             # install a package
pip install requests==2.31.0     # specific version
pip install "fastapi[all]"       # with extras
pip install -U requests          # upgrade
pip uninstall requests
pip list                         # installed packages
pip show requests                # package details
```

## requirements.txt (package.json equivalent)
```bash
pip freeze > requirements.txt    # save current deps
pip install -r requirements.txt  # install all deps
```
Example `requirements.txt`:
```
requests==2.31.0
fastapi>=0.110.0
python-dotenv
```

## Modern tooling
| Tool | What it is | npm analogue |
| ---- | ---------- | ------------ |
| `pip` | package installer | `npm install` |
| `venv` | environment isolation | `node_modules` |
| `pyproject.toml` | project metadata + deps | `package.json` |
| `pipx` | install CLI apps globally & isolated | `npm i -g` |
| `uv` | fast all-in-one (installer + venv) | `npm`/`pnpm` (very fast) |
| `poetry` | dependency & packaging manager | `npm`/`yarn` |

## `pyproject.toml` (modern project config)
```toml
[project]
name = "my-app"
version = "0.1.0"
dependencies = [
    "requests>=2.31",
    "fastapi>=0.110",
]
```

## Quick uv example (recommended modern workflow)
```bash
pip install uv                   # or: pipx install uv
uv venv                          # create venv
uv pip install requests          # super fast installs
uv run script.py                 # run in the env
```

## .gitignore essentials for Python
```
.venv/
__pycache__/
*.pyc
.env
.pytest_cache/
*.egg-info/
dist/
build/
```
