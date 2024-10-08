import sys
import logging
from xxlimited_35 import error

from utils import string_to_operator
from logger_helper import get_logger

logger = get_logger('app')
# error_loger = get_logger('app.error_loger')
# logger.setLevel('INFO')
# error_loger.setLevel('ERROR')

# custom_handler = logging.StreamHandler(stream=sys.stdout)
# logger.parent.addHandler(custom_handler)
# formatter = logging.Formatter(fmt='%(levelname)s | %(name)s | %(asctime)s | %(lineno)d | %(message)s')
# custom_handler.setFormatter(formatter)

def calc(args):
    logger.debug(f'Arguments: {args}')
    num_1 = args[0]
    operator = args[1]
    num_2 = args[2]

    try:
        num_1 = float(num_1)
    except ValueError as e:
        error_loger.error(msg=f'Error while converting number 1 {e}')


    try:
        num_2 = float(num_2)
    except ValueError as e:
        error_loger.error(msg=f'Error while converting number 2 {e}')


    operator_func = string_to_operator(operator)

    result = operator_func(num_1, num_2)

    logger.debug(f'Result: {result}')
    logger.debug(f'{num_1} {operator} {num_2} = {result}')


if __name__ == '__main__':
    logging.basicConfig(level='DEBUG')
    # calc(sys.argv[1:])
    calc('2-3')
