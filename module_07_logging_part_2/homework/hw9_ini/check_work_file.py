import logging.config
from dict_config import dict_config

logging.config.dictConfig(dict_config)
app_logger = logging.getLogger('appLogger')

# logging.config.fileConfig('logging_conf.ini') #запуск через .ini файл
# app_logger = logging.getLogger('appLogger')

app_logger.debug('Проверка на уровне DEBUG')
app_logger.info('Проверка на уровне INFO')
app_logger.warning('Проверка на уровне WARNING')
