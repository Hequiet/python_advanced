import sys
import logging
from xxlimited_35 import error
import logging_tree
from utils import string_to_operator
from logger_helper import get_logger

logger = get_logger('app')
def calc(args):
    logger.debug('ÎŒØ∏‡°⁄·°€йцукен')
    logger.debug(f'Arguments: {args}')
    num_1 = args[0]
    operator = args[1]
    num_2 = args[2]

    try:
        num_1 = float(num_1)
    except ValueError as e:
        logger.error(msg=f'Error while converting number 1 {e}')


    try:
        num_2 = float(num_2)
    except ValueError as e:
        logger.error(msg=f'Error while converting number 2 {e}')


    operator_func = string_to_operator(operator)

    result = operator_func(num_1, num_2)

    logger.debug(f'Result: {result}')
    logger.debug(f'{num_1} {operator} {num_2} = {result}')


if __name__ == '__main__':
    # logging.basicConfig(level='DEBUG')
    # calc(sys.argv[1:])
    calc('2-3')
    with open('logging_tree.txt', 'w', encoding='utf-8') as file:
        file.write(logging_tree.format.build_description())
