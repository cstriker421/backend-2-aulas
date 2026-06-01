.PHONY: all exercise challenge clean

# Default: runs both
all: exercise challenge

# Individual targets
exercise:
	@echo ">>> Running Exercise (basic logging)..."
	cd exercise && uv run python main.py

challenge:
	@echo ">>> Running Challenge (rotating logs)..."
	cd challenge && uv run python main.py

# Removes generated log files
clean:
	@echo ">>> Cleaning log files..."
	rm -rf exercise/logs challenge/logs
	@echo "Done."