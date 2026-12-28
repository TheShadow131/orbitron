# Installation

This guide covers setting up Orbitron for development and running its checks.
Production deployment instructions are not yet available.

## Contents

<!--
When updating this guide, keep the index current using the following format:

- [Section name](#section-anchor) - Brief description.
-->

- [Development](#development) - Set up and work on the project locally.
  - [Requirements](#requirements) - Software and credentials needed.
  - [Windows](#windows) - Set up the project using Command Prompt.
  - [Linux](#linux) - Set up the project using a terminal.
  - [Useful commands](#useful-commands) - Run checks, tests, and formatting.
- [Production](#production) - Deployment status.

## Development

Use the steps for your operating system to clone the repository, install
dependencies, and configure the bot.

### Requirements

| Requirement | Purpose | Version | Link |
| --- | --- | --- | --- |
| Python | Run Orbitron and its development tools. | 3.13 or newer | [Download Python](https://www.python.org/downloads/) |
| Git | Clone the repository and manage changes. | No minimum specified | [Install Git](https://git-scm.com/install/) |
| uv | Install dependencies and run project commands. | No minimum specified | [Install uv](https://docs.astral.sh/uv/getting-started/installation/) |

Running the bot also requires a Discord application and bot token. The
automated tests do not require a token or a connection to Discord.

### Windows

In Command Prompt, clone the repository and install its dependencies:

```cmd
git clone https://github.com/TheShadow131/orbitron.git
cd orbitron
uv sync --locked
uv run --locked pre-commit install
copy .env.example .env
```

Open `.env` in a text editor and set `DISCORD_TOKEN` to your bot token. Enable
**Message Content Intent** under **Bot > Privileged Gateway Intents** in the
[Discord Developer Portal](https://discord.com/developers/applications), then
start the bot:

```cmd
uv run --locked python -m orbitron
```

### Linux

In a terminal, clone the repository and install its dependencies:

```bash
git clone https://github.com/TheShadow131/orbitron.git
cd orbitron
uv sync --locked
uv run --locked pre-commit install
cp .env.example .env
```

Open `.env` in a text editor and set `DISCORD_TOKEN` to your bot token. Enable
**Message Content Intent** under **Bot > Privileged Gateway Intents** in the
[Discord Developer Portal](https://discord.com/developers/applications), then
start the bot:

```bash
uv run --locked python -m orbitron
```

On either system, you can set `DISCORD_TOKEN` as an environment variable
instead. Keep the token private and never commit `.env` or other secrets.

### Useful commands

Run these commands from the repository root:

| Command | Purpose |
| --- | --- |
| `uv run --locked pre-commit run --all-files` | Run all hooks against tracked files. |
| `uv run --locked ruff check .` | Check Python lint rules. |
| `uv run --locked ruff format --check .` | Check Python formatting. |
| `uv run --locked mypy` | Check Python types. |
| `uv run --locked python -m unittest discover -s tests` | Run the test suite. |

Pre-commit checks for problems without applying fixes. To apply Ruff's available
automatic fixes and formatting manually, run:

```bash
uv run --locked ruff check --fix .
uv run --locked ruff format .
```

Review the changes and rerun the checks before committing.

## Production

**Work in progress:** Production installation and deployment procedures have
not yet been defined.