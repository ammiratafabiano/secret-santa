import logging
from datetime import datetime

from costants import LOGS_DIR

logger = logging.getLogger(__name__)


def format_name(username, first_name, last_name):
    if username:
        return username
    parts = [n for n in (first_name, last_name) if n]
    return " ".join(parts) if parts else "NO_NAME"


def write_log(title: str, text: str):
    try:
        if not text:
            return
        now = datetime.now().strftime("%Y%m%d%H%M%S")
        log_file = LOGS_DIR / f"{title}_{now}.txt"
        log_file.write_text(text, encoding="utf-8")
    except Exception:
        logger.exception("Problem writing log file.")
