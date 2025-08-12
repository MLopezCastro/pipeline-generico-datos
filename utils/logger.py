import logging, sys
from logging.handlers import RotatingFileHandler

_LEVELS = {
    "DEBUG": logging.DEBUG, "INFO": logging.INFO, "WARNING": logging.WARNING,
    "ERROR": logging.ERROR, "CRITICAL": logging.CRITICAL,
}

def get_logger(name: str = "pipeline", level: str = "INFO", log_file: str | None = None):
    logger = logging.getLogger(name)
    if logger.handlers:
        return logger

    logger.setLevel(_LEVELS.get(level.upper(), logging.INFO))

    formatter = logging.Formatter(
        fmt="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    ch = logging.StreamHandler(sys.stdout)
    ch.setFormatter(formatter)
    logger.addHandler(ch)

    if log_file:
        fh = RotatingFileHandler(log_file, maxBytes=1_000_000, backupCount=2, encoding="utf-8")
        fh.setFormatter(formatter)
        logger.addHandler(fh)

    return logger

