#  Asyncio / FastAPI – exercise & challenge runner
#
#  Both targets start a long-running uvicorn server.
#  Stop with Ctrl+C.
.PHONY: all exercise challenge lint clean help

## all       – run exercise then challenge (sequentially, Ctrl-C each)
all: exercise challenge

## exercise  – FastAPI + asyncio.gather demo  (port 8000)
exercise:
	@echo "══════════════════════════════════════════════════════"
	@echo "  Exercise : asyncio.gather endpoint"
	@echo "  Swagger  : http://localhost:8000/docs"
	@echo "  Stop     : Ctrl+C"
	@echo "══════════════════════════════════════════════════════"
	uv run exercise/main.py

## challenge – aiohttp async web scraper     (port 8001)
challenge:
	@echo "══════════════════════════════════════════════════════"
	@echo "  Challenge : async aiohttp scraper"
	@echo "  Swagger   : http://localhost:8001/docs"
	@echo "  Stop      : Ctrl+C"
	@echo "══════════════════════════════════════════════════════"
	uv run challenge/main.py

## lint      – syntax-check both scripts without starting a server
lint:
	@echo "Checking exercise/main.py …"
	uv run python -c "import ast, pathlib; ast.parse(pathlib.Path('exercise/main.py').read_text()); print('  OK')"
	@echo "Checking challenge/main.py …"
	uv run python -c "import ast, pathlib; ast.parse(pathlib.Path('challenge/main.py').read_text()); print('  OK')"

## clean     – remove __pycache__ directories
clean:
	@find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	@echo "Cleaned __pycache__ directories."

## help      – show this message
help:
	@echo ""
	@echo "Usage: make [target]"
	@echo ""
	@grep -E '^##' $(MAKEFILE_LIST) | sed 's/^## /  /'
	@echo ""