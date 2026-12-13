import os
import logging
from logging.handlers import RotatingFileHandler
from logging import StreamHandler

CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
APP_DIR = CURRENT_DIR
while os.path.basename(APP_DIR) != "censoescolardata" and os.path.dirname(APP_DIR) != APP_DIR:
    APP_DIR = os.path.dirname(APP_DIR)

LOG_PATH = os.path.join(APP_DIR, "app.log")


class FlushRotatingFileHandler(RotatingFileHandler):
    def emit(self, record):
        super().emit(record)
        self.flush()


logger = logging.getLogger("censoescolardata")
logger.setLevel(logging.INFO)
logger.propagate = False

if not logger.handlers:
    formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")

    # Terminal
    stream_handler = StreamHandler()
    stream_handler.setLevel(logging.INFO)
    stream_handler.setFormatter(formatter)
    logger.addHandler(stream_handler)

    # Arquivo com flush imediato em UTF-8
    file_handler = FlushRotatingFileHandler(
        LOG_PATH, maxBytes=1_048_576, backupCount=3, encoding="utf-8", delay=True
    )
    file_handler.setLevel(logging.INFO)
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)