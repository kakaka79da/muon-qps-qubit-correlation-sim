PYTHON ?= python3
VENV ?= .venv

.PHONY: setup run test lint format

setup:
	$(PYTHON) -m venv $(VENV)
	. $(VENV)/bin/activate && pip install --upgrade pip
	. $(VENV)/bin/activate && pip install -r requirements.txt -r requirements-dev.txt

run:
	$(PYTHON) main.py

test:
	pytest

lint:
	ruff check .

format:
	ruff format .
