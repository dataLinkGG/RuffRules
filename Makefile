RUFF = poetry run ruff

lint:
	$(RUFF) check src/

fix:
	$(RUFF) check --fix src/

fix-unsafe:
	$(RUFF) check --fix src/ --unsafe-fixes

fmt:
	$(RUFF) format src/

check-fmt:
	$(RUFF) format --check src/

check-lint:
	$(RUFF) check src/

restore:
	git restore src/
