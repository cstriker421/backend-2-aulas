.PHONY: help run-exercise run-challenge install lint format

PYTHON   := uv run
UVICORN  := $(PYTHON) python -m uvicorn
PORT     ?= 8000

help: ## Shows this help message
	@grep -E '^[a-zA-Z_-]+:.*##' $(MAKEFILE_LIST) \
		| awk 'BEGIN {FS = ":.*##"}; {printf "  \033[36m%-18s\033[0m %s\n", $$1, $$2}'

# Dependencies
install: ## Installs all dependencies via uv
	uv sync
	uv add uvicorn strawberry-graphql
	uv add starlette

# Runs servers
run-exercise: # Runs the Exercise GraphQL server (port 8000)
	$(UVICORN) exercise.main:app --reload --port $(PORT)
run-challenge:	# Runs the Challenge GraphQL server (port 8000)
	$(UVICORN) challenge.main:app --reload --port $(PORT)

# Code quality
lint: ## Lint with ruff
	$(PYTHON) ruff check exercise/ challenge/
format: ## Format with ruff
	$(PYTHON) ruff format exercise/ challenge/