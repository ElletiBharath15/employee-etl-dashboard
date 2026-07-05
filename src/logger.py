import logging
import os

# Create logs folder
os.makedirs("logs", exist_ok=True)

# Create logger
logger = logging.getLogger("etl_logger")
logger.setLevel(logging.INFO)

# Avoid duplicate handlers (VERY IMPORTANT)
if not logger.handlers:

    # File handler (writes to file)
    file_handler = logging.FileHandler("logs/etl.log")

    # Format
    formatter = logging.Formatter(
        "%(asctime)s - %(levelname)s - %(message)s"
    )

    file_handler.setFormatter(formatter)

    # Attach handler
    logger.addHandler(file_handler)

    # Optional console output
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)