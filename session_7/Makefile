.PHONY: install test test-exercise test-challenge clean help

help:
	@echo "Available targets:"
	@echo "  install         Install all dependencies via uv"
	@echo "  test            Run all tests (exercise + challenge)"
	@echo "  test-exercise   Run only the exercise model tests"
	@echo "  test-challenge  Run only the challenge API tests"
	@echo "  run-exercise    Run exercise/main.py sanity check"
	@echo "  run-challenge   Run challenge/main.py sanity check"
	@echo "  clean           Remove __pycache__ and .pytest_cache directories"

install:
	uv pip install django djangorestframework pytest pytest-django

test: test-exercise test-challenge

test-exercise:
	uv run pytest exercise/ -v

test-challenge:
	uv run pytest challenge/ -v

run-exercise:
	uv run python exercise/main.py

run-challenge:
	uv run python challenge/main.py

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type d -name ".pytest_cache" -exec rm -rf {} +