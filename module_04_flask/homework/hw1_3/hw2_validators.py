"""
Довольно неудобно использовать встроенный валидатор NumberRange для ограничения числа по его длине.
Создадим свой для поля phone. Создайте валидатор обоими способами.
Валидатор должен принимать на вход параметры min и max — минимальная и максимальная длина,
а также опциональный параметр message (см. рекомендации к предыдущему заданию).
"""
from typing import Optional

from flask_wtf import FlaskForm
from wtforms import Field, ValidationError


def number_length(min: int = 100000000, max: int = 9999999999, message: Optional[str] = None):
    message = f'Range number in {min} to {max}'

    def _number_length(form, field):
        '''
        Функция проверяющая, находится ли переданное число в нужных пределах
        :return:
        '''
        if isinstance(field.data, int):
            if field.data < min or field.data > max:
            # TODO В задании имелась ввиду проверка разрядности (в тексте задания "длины") числа, это значительно удобнее,
            #  чем указывать само число, особенно если оно очень большое
                raise ValidationError(message)
        else:
            raise ValidationError('Work only with number')

    return _number_length


class NumberLength:
    def __init__(self, min: int = 100000000, max: int = 9999999999, message: Optional[str] = None):
        self.min = min
        self.max = max
        message = f'Range number in {self.min} to {self.max}'
        self.message = message

    def __call__(self, form, field):
        if isinstance(field.data, int):
            if field.data < self.min or field.data > self.max:
                raise ValidationError(self.message)
        else:
            raise ValidationError('Work only with number')
