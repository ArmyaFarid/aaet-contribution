import logging
from logging.handlers import RotatingFileHandler

from app.core.config import settings


def setup_logging() -> None:
    handler = RotatingFileHandler(
        f"{settings.LOG_DIR}/app.log",
        maxBytes=10_000_000,  # 10MB
        backupCount=5,
    )
    handler.setFormatter(
        logging.Formatter("%(asctime)s %(levelname)s %(name)s %(message)s")
    )

    logging.getLogger().addHandler(handler)
    logging.getLogger().setLevel(logging.INFO)
