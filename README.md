# SilkRoadNLP 2027

This repo houses all experiments by Team Treehouse for the Tajik-Farsi transliteration shared task at SilkRoadNLP 2027 Workshop!

## Setup with uv

1. Install uv:

   ```bash
   curl -LsSf https://astral.sh/uv/install.sh | sh
   ```
   or
   ```bash
   brew install uv
   ```

2. Common commands

| Task | Command |
| --- | --- |
| Run a script in the project env | `uv run python path/to/script.py` |
| Add a dependency | `uv add <package>` |
| Add a dev-only dependency | `uv add --dev <package>` |
| Remove a dependency | `uv remove <package>` |
| Sync env after pulling changes | `uv sync` |
| Activate the venv | `source .venv/bin/activate` (`deactivate` to exit) |

## Layout

```
data/              # Tajik–Farsi datasets
src/               # scripts (main.py, eval.py)
```
