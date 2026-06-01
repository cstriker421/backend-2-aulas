import logging
import os

# Creates the output directory if it doesn't exist
os.makedirs("logs", exist_ok=True)

# Configures the root logger
logging.basicConfig(
    level=logging.DEBUG,                          # captures all levels
    format="%(asctime)s | %(levelname)-8s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    handlers=[
        logging.FileHandler("logs/exercise.log"),  # writes to file
        logging.StreamHandler(),                   # prints to console
    ],
)

logger = logging.getLogger(__name__)

# Emits one message per severity level
logger.debug("DEBUG   – fine-grained diagnostic info (ie. variable values)")
logger.info("INFO    – normal operational event (ie. server started)")
logger.warning("WARNING – something unexpected but recoverable (ie. low disk)")
logger.error("ERROR   – a failure that needs attention (ie. file not found)")

print("\nDone! Check logs/exercise.log for the output.")