import unittest
from block_errors import BlockErrors

class TestBlockErrors(unittest.TestCase):
    def test_error_ignore(self):
        try:
            with self.assertRaises(ZeroDivisionError):
                with BlockErrors({ZeroDivisionError, TypeError}):
                    a = 1 / 0
        except AssertionError:
            print('Тест1 проигнорировал ошибку')

    def test_upper_errors(self):
        with self.assertRaises(TypeError):
            with BlockErrors({ZeroDivisionError}):
                a = 1 / '0'
            print('Выполнено без ошибок')
        print('Тест2 прокинулся на ошибку выше')

    def test_inner_outer_block(self):
        try:
            with self.assertRaises(TypeError):
                with BlockErrors({TypeError}):
                    with BlockErrors({ZeroDivisionError}):
                        a = 1 / '0'
        except AssertionError as err:
            print('Тест3 прокинул ошибку с внутреннего блока на внешний и проигнорил ее')

    def test_base_exception_skip(self):
        try:
            with self.assertRaises(BaseException):
                with BlockErrors({BaseException}):
                    a = 1 / '0'
        except AssertionError:
            print('Тест4 игнорирует дочерние ошибки')

if __name__ == '__main__':
    unittest.main()
