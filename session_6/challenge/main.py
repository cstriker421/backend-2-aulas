import logging
import logging.handlers
import os

# Output directory
LOG_DIR = "logs"
os.makedirs(LOG_DIR, exist_ok=True)

# Formatter with detailed timestamps
DETAILED_FORMAT = (
    "%(asctime)s.%(msecs)03d %(tzname)s"   # (ie. 2024-05-01 13:45:22.847 UTC)
    " | %(levelname)-8s"                    # (ie. INFO)
    " | %(name)s:%(lineno)d"               # (ie. myapp.core:42)
    " | %(message)s"
)
DATE_FORMAT = "%Y-%m-%d %H:%M:%S"

formatter = logging.Formatter(fmt=DETAILED_FORMAT, datefmt=DATE_FORMAT)

# Patch: %(tzname)s isn't a built-in LogRecord field, so it's injected
import time

class TimezoneFormatter(logging.Formatter):
    """Formatter that appends the local timezone abbreviation to asctime."""

    def formatTime(self, record, datefmt=None):
        ct = self.converter(record.created)
        if datefmt:
            s = time.strftime(datefmt, ct)
        else:
            s = time.strftime("%Y-%m-%d %H:%M:%S", ct)
        tz = time.strftime("%Z", ct)    # ie. "UTC", "EST", "CET"
        return f"{s} [{tz}]"

detailed_fmt = TimezoneFormatter(
    fmt=(
        "%(asctime)s"
        " | %(levelname)-8s"
        " | %(name)s:%(lineno)d"
        " | %(message)s"
    ),
    datefmt=DATE_FORMAT,
)

# Handler A - all levels, rotates daily, keeps 7 days
all_handler = logging.handlers.TimedRotatingFileHandler(
    filename=os.path.join(LOG_DIR, "app.log"),
    when="midnight",        # rotates at midnight
    interval=1,             # every 24 hours
    backupCount=7,          # keeps the last 7 rotated files
    encoding="utf-8",
    utc=False,              # uses local time for rotation
)
all_handler.suffix = "%Y-%m-%d"   # ie. app.log.2024-05-01
all_handler.setLevel(logging.DEBUG)
all_handler.setFormatter(detailed_fmt)

# Handler B - errors only, rotates daily, keeps 30 days
error_handler = logging.handlers.TimedRotatingFileHandler(
    filename=os.path.join(LOG_DIR, "errors.log"),
    when="midnight",
    interval=1,
    backupCount=30,
    encoding="utf-8",
    utc=False,
)
error_handler.suffix = "%Y-%m-%d"
error_handler.setLevel(logging.ERROR)
error_handler.setFormatter(detailed_fmt)

# Handler C - console (DEBUG and above)
console_handler = logging.StreamHandler()
console_handler.setLevel(logging.DEBUG)
console_handler.setFormatter(detailed_fmt)

# Assembles the named logger
logger = logging.getLogger("myapp")
logger.setLevel(logging.DEBUG)  # lets the handlers decide what to keep
logger.addHandler(all_handler)
logger.addHandler(error_handler)
logger.addHandler(console_handler)

# Emits messages at every level─────────────────────────────────────────
logger.debug("App starting – reading configuration file")
logger.info("Server listening on http://0.0.0.0:8080")
logger.warning("Config value 'timeout' not set – using default 30 s")
logger.error("Failed to connect to database: connection refused")

try:
    result = 1 / 0
except ZeroDivisionError:
    # exc_info=True appends the full traceback to the log entry
    logger.error("Unexpected arithmetic error", exc_info=True)

logger.info("Graceful shutdown complete")

print(
    "\nDone! Check:\n"
    "  logs/app.log    – all messages (rotates daily, 7-day history)\n"
    "  logs/errors.log – ERROR+ only  (rotates daily, 30-day history)\n"
)