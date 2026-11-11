.DEFAULT_GOAL := bootstrap
PYTHON ?= python3

.PHONY: bootstrap install check-deps
bootstrap install check-deps:
	@command -v "$(PYTHON)" >/dev/null 2>&1 || { echo "Pakky setup requires Python 3.11 or newer ($(PYTHON))." >&2; exit 1; }
	@"$(PYTHON)" src/bootstrap.py $(if $(filter check-deps,$@),--check)
