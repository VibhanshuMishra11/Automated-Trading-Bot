import logging
from config import config

def setup_logger(name=_name_):
    level = getattr(logging, config.LOG_LEVEL.upper(), logging.INFO)
    logger = logging.getLogger(name)
    if not logger.handlers:
        ch = logging.StreamHandler()
        fmt = '%(asctime)s %(levelname)s %(name)s: %(message)s'
        ch.setFormatter(logging.Formatter(fmt))
        logger.addHandler(ch)
    logger.setLevel(level)
    return logger

logger = setup_logger('trading_bot')