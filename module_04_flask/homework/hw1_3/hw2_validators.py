"""
Довольно неудобно использовать встроенный валидатор NumberRange для ограничения числа по его длине.
Создадим свой для поля phone. Создайте валидатор обоими способами.
Валидатор должен принимать на вход параметры min и max — минимальная и максимальная длина,
а также опциональный параметр message (см. рекомендации к предыдущему заданию).
"""
from typing import Optional

from flask_wtf import FlaskForm
from wtforms import Field, ValidationError


def number_length(min: int = 11, max: int = 10, message: Optional[str] = None):
    message = f'Length number in {min-1} to {max-2}'

    def _number_length(form, field):
        '''
        Функция проверяющая, находится ли переданное число в нужных пределах
        :return:
        '''
        if isinstance(field.data, int):
            if min <= len(str(field.data)) <= max:
            # TODO В задании имелась ввиду проверка разрядности (в тексте задания "длины") числа, это значительно удобнее,
            #  чем указывать само число, особенно если оно очень большое
                raise ValidationError(message)
        else:
            raise ValidationError('Work only with number')

    return _number_length


class NumberLength:
    def __init__(self, min: int = 11, max: int = 12, message: Optional[str] = None):
        self.min = min
        self.max = max
        message = f'Length number in {self.min-1} to {self.max-2}'
        self.message = message

    def __call__(self, form, field):
        if isinstance(field.data, int):
            if self.min <= len(str(field.data)) <= self.max:
                raise ValidationError(self.message)
        else:
            raise ValidationError('Work only with number')
