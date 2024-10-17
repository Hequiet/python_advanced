import logging
import sys


class LevelFileHandler(logging.Handler):
    def __init__(self, file_name, mode='a'):
        super().__init__()
        self.file_name = file_name
        self.mode = mode

    def emit(self, record: logging.LogRecord) -> None:
        message = self.format(record)
        level = record.levelname.lower()
        with open(f'calc_{level}.log', self.mode, encoding='utf-8') as file:
            file.write(message + '\n')


def get_logger(name):
    logging.basicConfig(
        format='%(levelname)s | %(name)s | %(asctime)s | %(lineno)d | %(message)s',
        level='DEBUG',
        handlers=[LevelFileHandler(file_name='logger.log'), logging.StreamHandler()]
    )
    logger = logging.getLogger(name)
    return logger
