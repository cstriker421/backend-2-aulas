# Makefile — CrewAI Agent Tutorial
# Requires: uv (https://github.com/astral-sh/uv), Python 3.12, Docker Dev Container

.DEFAULT_GOAL := help
PYTHON        := uv run python
QUERY         ?= hello          # overrides at call-site: make run-agent QUERY="hi there"

# Colours 
BOLD  := \033[1m
RESET := \033[0m
GREEN := \033[32m
CYAN  := \033[36m

# HELP
.PHONY: help
help:		# Shows this help message
	@echo ""
	@echo "$(BOLD)CrewAI Agent Tutorial$(RESET)"
	@echo "────────────────────────────────────────────────────"
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) \
		| awk 'BEGIN {FS = ":.*?## "}; {printf "  $(CYAN)%-22s$(RESET) %s\n", $$1, $$2}'
	@echo ""
	@echo "  Override QUERY at call time:"
	@echo "    make run-agent QUERY=\"python\""
	@echo "    make run-challenge QUERY=\"tell me about crewai\""
	@echo ""

# SETUP
.PHONY: init
init:		# Initialises a new uv project (run once)
	uv init --python 3.12 || true   # no-op if pyproject.toml already exists

.PHONY: install
install:	# Installs all dependencies via uv
	uv add crewai crewai-tools
	@echo "$(GREEN)✔ Dependencies installed$(RESET)"

.PHONY: setup
setup: init install		# Full first-time setup (init + install)
	@echo "$(GREEN)✔ Setup complete — you're ready to go!$(RESET)"

# EXERCISE - simple agent (single predefined response)
.PHONY: run-agent
run-agent:	## Runs the simple agent  [QUERY=hello]
	@echo "$(BOLD)Running simple agent with query: '$(QUERY)'$(RESET)"
	$(PYTHON) agent.py $(QUERY)

# CHALLENGE - enhanced agent (multiple keyword → response mappings)
.PHONY: run-challenge
run-challenge:	## Run the enhanced agent  [QUERY=hello]
	@echo "$(BOLD)Running enhanced agent with query: '$(QUERY)'$(RESET)"
	$(PYTHON) agent_challenge.py $(QUERY)

.PHONY: demo-challenge
demo-challenge:	## Demo the enhanced agent across ALL built-in keywords
	@echo "$(BOLD)Running enhanced agent demo (all keywords)$(RESET)"
	$(PYTHON) agent_challenge.py

# QUALITY
.PHONY: lint
lint:		# Lints the project with ruff
	uv run ruff check .

.PHONY: format
format:		# Auto-formats the project with ruff
	uv run ruff format .

.PHONY: typecheck
typecheck:	# Static type-check with mypy
	uv run mypy agent.py agent_challenge.py

# CLEAN
.PHONY: clean
clean:		## Removes caches and build artefacts
	find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name ".mypy_cache" -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name ".ruff_cache" -exec rm -rf {} + 2>/dev/null || true
	@echo "$(GREEN)✔ Clean$(RESET)"