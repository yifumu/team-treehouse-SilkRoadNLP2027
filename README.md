# SilkRoadNLP 2027

Tajik–Farsi NLP research.

## Setup

This project uses [uv](https://docs.astral.sh/uv/) to manage Python and dependencies.

1. Install uv (if you don't have it):

   ```bash
   # macOS / Linux
   curl -LsSf https://astral.sh/uv/install.sh | sh
   # or: brew install uv
   ```

   On Windows, use the installer command from the uv docs.

2. Clone the repo and install everything:

   ```bash
   git clone <repo-url>
   cd team-treehouse-SilkRoadNLP2027
   uv sync
   ```

   `uv sync` downloads the pinned Python version (see `.python-version`), creates `.venv/`, and installs the exact dependency versions from `uv.lock`.

## Common commands

| Task | Command |
| --- | --- |
| Run a script in the project env | `uv run python path/to/script.py` |
| Add a dependency | `uv add <package>` |
| Add a dev-only dependency | `uv add --dev <package>` |
| Remove a dependency | `uv remove <package>` |
| Sync env after pulling changes | `uv sync` |
| Activate the venv manually | `source .venv/bin/activate` (`deactivate` to exit) |

`uv add` and `uv remove` update both `pyproject.toml` and `uv.lock`. Commit both files.

## Layout

```
data/              # Tajik–Farsi TSV datasets
src/silkroadnlp/   # project package
```
