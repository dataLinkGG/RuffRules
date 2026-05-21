RUFF = poetry run ruff

lint:
	$(RUFF) check src/

fix:
	$(RUFF) check --fix src/

fmt:
	$(RUFF) format src/

check-all:
	$(RUFF) check src/ --select ALL
