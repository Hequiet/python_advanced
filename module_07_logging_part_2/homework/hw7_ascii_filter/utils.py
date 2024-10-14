
from typing import Union, Callable
from operator import sub, mul, truediv, add
import logging
import logging.config
from logger_utils_helper import dict_config


OPERATORS = {
    '+': add,
    '-': sub,
    '*': mul,
    '/': truediv,
}

Numeric = Union[int, float]
logging.config.dictConfig(dict_config)
logger = logging.getLogger('my_logger.utils')

def string_to_operator(value: str) -> Callable[[Numeric, Numeric], Numeric]:
    """
    Convert string to arithmetic function
    :param value: basic arithmetic function
    """
    logger.info('Запускается преобразование строки в оператор')
    if not isinstance(value, str):
        logging.error('wrong operator type')
        # print("wrong operator type", value)
        raise ValueError("wrong operator type")

    if value not in OPERATORS:
        logger.error('wrong operator value')
        # print("wrong operator value", value)
        raise ValueError("wrong operator value")

    return OPERATORS[value]
