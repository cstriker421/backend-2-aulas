"""
Run with:
    uv run python main.py
"""

import os
import sys

def main() -> None:
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "secureapp.settings")

    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Could not import Django. Make sure it is installed and "
            "available on your PYTHONPATH."
        ) from exc

    # Defaults to runserver when called without arguments
    argv = sys.argv if len(sys.argv) > 1 else [sys.argv[0], "runserver"]
    execute_from_command_line(argv)

if __name__ == "__main__":
    main()