import logging
import sys
# from logging import LogRecord
# from pyexpat.errors import messages
#
# from module_07_logging_part_2.homework.hw3_level_file_handler.app import formatter, logger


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
        # TODO На самом деле уровней сообщений намного больше, поэтому, чтобы не дублировать код, имя файла лога
        #  эффективнее формировать динамически с учетом "уровня" записи:
        #  "<base_name>_<level>.log"
        #  где base_name передается через параметр при создании вашего хенлера, а уровень можно получить из объекта записи:
        #  level = record.levelname.lower()
def get_logger(name):
    logging.basicConfig(
        format='%(levelname)s | %(name)s | %(asctime)s | %(lineno)d | %(message)s',
        level='DEBUG',
        handlers=[LevelFileHandler(file_name='logger.log'), logging.StreamHandler()]
                        )
    logger = logging.getLogger(name)
    return logger

