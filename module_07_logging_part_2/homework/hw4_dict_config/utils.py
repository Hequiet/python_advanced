
from typing import Union, Callable
from operator import sub, mul, truediv, add
import logging
from logger_helper import get_logger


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
        logger.error('wrong operator value')
        # print("wrong operator value", value)
        raise ValueError("wrong operator value")

    return OPERATORS[value]
