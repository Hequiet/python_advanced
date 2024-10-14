import logging
import sys


dict_config = {
    "version": 1,
    "disable_existing_loggers": False,
    "formatters": {
        "base": {
            'format': '%(levelname)s | %(name)s | %(asctime)s | %(lineno)d | %(message)s'
        }
    },
    "handlers": {
        "console": {
            "class": "logging.StreamHandler",
            "level": "INFO",
            "formatter": "base"
        },
        "file": {
            "class": "logging.handlers.TimedRotatingFileHandler",
            "when": "h",
            "interval": 10,
            "backupCount": 2,
            "formatter": "base",
            "level": "INFO",
            "filename": "utils.log"
        }
    },
    "loggers": {
        "my_logger": {
            "level": "INFO",
            "handlers": ["file", "console"],
         }
    },
}
