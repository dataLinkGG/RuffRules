# Description

This project intentionally violates all the rules of the configured linter (Ruff), on pyproject.toml file, to demonstrate warnings and errors as well as fixes for each rule.

# Dependencies

- Windows Subsystem for Linux (WSL)
- Poetry (version 2.4.1)
- Ruff (version 0.15.14) — installed via Poetry
- Python 3.12.3

## Line endings

`^M` in diffs is a carriage return (`\r`) from Windows CRLF line endings. This repo uses Unix LF only. `.gitattributes` and `.editorconfig` enforce that on commit and in the editor. If `^M` reappears after editing on Windows, run in WSL from the project root:

```bash
sed -i 's/\r$//' src/*.py
```

Then use `git add --renormalize .` once Git is initialized.

# Setup

## Initialize WSL (Windows Subsystem for Linux)

```bash
wsl
```

## Install Poetry

```bash
curl -sSL https://install.python-poetry.org/ | python3 -
```

```bash
nano ~/.bashrc
```
export PATH="/home/operador/.local/bin:$PATH”
```

Add the following line to the ~/.bashrc file (adapt the path to your own):

```bash
/home/memes/.local/bin
```

```bash
source ~/.bashrc
```

```bash
poetry --version
```

Example output:

```bash
Poetry (version 2.4.1)
```

## Initialize Poetry Project

```bash
poetry init --no-interaction
poetry install
```

Expected: pyproject.toml file created, lock file created and virtual environment initialized.

## Initialize Git

```bash
git init
```
