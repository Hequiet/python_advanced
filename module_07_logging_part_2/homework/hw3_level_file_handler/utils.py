
from typing import Union, Callable
from operator import sub, mul, truediv, add
import logging
from logger_helper import get_logger


from module_07_logging_part_2.materials.big_application.workers.worker3 import logger

utils_logger = logging.getLogger('utils')

OPERATORS = {
    '+': add,
    '-': sub,
    '*': mul,
    '/': truediv,
}

Numeric = Union[int, float]
logger = get_logger('utils')

def string_to_operator(value: str) -> Callable[[Numeric, Numeric], Numeric]:
    """
    Convert string to arithmetic function
    :param value: basic arithmetic function
    """
    if not isinstance(value, str):
        logging.exception('wrong operator type')
        # print("wrong operator type", value)
        raise ValueError("wrong operator type")

    if value not in OPERATORS:
        utils_logger.error('wrong operator value')
        # print("wrong operator value", value)
        raise ValueError("wrong operator value")

    return OPERATORS[value]
