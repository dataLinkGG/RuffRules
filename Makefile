lint:
    ruff check src/

fix:
    ruff check --fix src/

fmt:
    ruff format src/

check-all:
    ruff check src/ --select ALL