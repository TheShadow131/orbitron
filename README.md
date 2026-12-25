# Orbitron

A modern Discord bot written in Python, built with discord.py, designed to be modular and easily extendable with custom extensions.

## Setup and Run

1. Clone repo:
```bash
git clone https://github.com/TheShadow131/orbitron.git
cd orbitron
```

2. Install uv:

Install uv using the [official instructions](https://docs.astral.sh/uv/getting-started/installation/). Python 3.13 or newer is required.

3. Install dependencies:
```bash
uv sync
```

4. Copy and configure environment variables:

Windows:
```cmd
copy .env.example .env
```

Open `.env` and replace the example value with your Discord bot token.

Linux:
```bash
cp .env.example .env
nano .env
```

You can use any text editor; `nano` is only an example.

Enable the **Message Content Intent** under **Bot > Privileged Gateway Intents**
in the [Discord Developer Portal](https://discord.com/developers/applications).

5. Run the package:
```bash
uv run python -m orbitron
```

## Code quality

After running `uv sync`, install the Git hooks:

```bash
uv run pre-commit install
```

Run all hooks against the repository with:

```bash
uv run pre-commit run --all-files
```

Pre-commit checks YAML syntax, linting, formatting, types, and tests. Ruff checks
docstrings without requiring a specific convention. The Python quality tools use
the versions in `uv.lock`; the YAML hook uses the version pinned in the
pre-commit configuration. Run the Python checks individually with:

```bash
uv run --locked ruff check .
uv run --locked ruff format --check .
uv run --locked mypy
```

Format Python files with `uv run --locked ruff format .` before committing.

## Tests

Run the standard-library `unittest` suite with:

```bash
uv run --locked python -m unittest discover -s tests
```