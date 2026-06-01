#  Multiprocessing – exercise & challenge runner
.PHONY: all exercise challenge clean help

# Default target: runs everything.
all: exercise challenge

## exercise  – factorial via multiprocessing
exercise:
	@echo "═══════════════════════════════════════"
	@echo "  Exercise : Factorial (multiprocessing)"
	@echo "═══════════════════════════════════════"
	uv run exercise/main.py

## challenge – sum-of-squares via Pool
challenge:
	@echo "════════════════════════════════════════════"
	@echo "  Challenge : Sum of squares (Pool)"
	@echo "════════════════════════════════════════════"
	uv run challenge/main.py

## clean     – remove __pycache__ directories
clean:
	@find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	@echo "Cleaned up __pycache__ directories."

## help      – show available targets
help:
	@echo ""
	@echo "Usage: make [target]"
	@echo ""
	@grep -E '^##' $(MAKEFILE_LIST) | sed 's/^## /  /'
	@echo ""