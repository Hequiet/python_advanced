import logging
import logging.config
import sys


class LevelFileHandler(logging.Handler):
    def __init__(self, file_name, mode='a'):
        super().__init__()
        self.file_name = file_name
        self.mode = mode

    def emit(self, record: logging.LogRecord)-> None:
        message = self.format(record)
        if record.levelname == 'ERROR':
            self.file_name = 'calc_error.log'
        elif record.levelname == 'DEBUG':
            self.file_name = 'calc_debug.log'
        with open(self.file_name, self.mode, encoding='utf-8') as file:
            file.write(message + '\n')


class ASCIIChecker(logging.Filter):
    def filter(self, record: logging.LogRecord):
        if record.msg.isascii():
            return True
        else:
            return False


dict_config = {
    "version": 1,
    "disable_existing_loggers": False,
    "formatters": {
        "base": {
            'format': '%(levelname)s | %(name)s | %(asctime)s | %(lineno)d | %(message)s'
        }
    },
    "filters":{
        "ascii_filter":{
            "()": ASCIIChecker
        }
    },
    "handlers": {
        "console": {
            "class": "logging.StreamHandler",
            "level": "DEBUG",
            "formatter": "base",
            "filters": ['ascii_filter']
        },
        "file": {
            "()": LevelFileHandler,
            "level": "DEBUG",
            "formatter": "base",
            "file_name": "customlogfile.log",
            "mode": "a"
        },
        "http_request": {
            "class": "logging.handlers.HTTPHandler",
            "level": "DEBUG",
            "formatter": "base",
            "host": "127.0.0.1:5000",
            "url": "/log",
            "method": "POST",
        }
    },
    "loggers": {
        "module_logger": {
            "level": "DEBUG",
            "handlers": ["console", "file", "http_request"],
        }
    }
}

def get_logger(name):
    logging.config.dictConfig(dict_config)
    logger = logging.getLogger(f'module_logger.{name}')
    return logger


