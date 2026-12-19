
import logging
from pathlib import Path


def get_logger(name):

    # Create logs directory if it does not exist
    log_directory = Path(__file__).parent.parent / "logs"
    log_directory.mkdir(exist_ok=True)

    log_file = log_directory / "api_automation.log"

    # Create logger
    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)

    # Avoid adding duplicate handlers
    if not logger.handlers:

        # File handler
        file_handler = logging.FileHandler(
            log_file,
            mode="a",
            encoding="utf-8"
        )

        # Log message format
        formatter = logging.Formatter(
            "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
        )

        file_handler.setFormatter(formatter)

        logger.addHandler(file_handler)

    return logger
