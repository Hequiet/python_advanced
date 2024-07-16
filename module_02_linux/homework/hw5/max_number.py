"""
Реализуйте endpoint, начинающийся с /max_number, в который можно передать список чисел, разделённых слешем /.
Endpoint должен вернуть текст «Максимальное переданное число {number}»,
где number — выделенное курсивом наибольшее из переданных чисел.

Примеры:

/max_number/10/2/9/1
Максимальное число: 10

/max_number/1/1/1/1/1/1/1/2
Максимальное число: 2

"""
import path
from flask import Flask

app = Flask(__name__)


@app.route('/max_number/<path:path>')
def max_number(path:path):
    """
    Функция которая принимает числа через '/' и проверяет их по типу, выдавая ошибку если число
    не является типом int
    :param path: числа передаваемые пользователем
    :return: максимальное число или ошибку типа
    """
    numb_list: list = path.split('/')
    try:
        int_numb: list = [int(i) for i in numb_list]
    except ValueError:
        return '<i>Ошибка типа</i>'
    max_numb: int = max(int_numb)
    return f'Максимальное число: {str(max_numb)}'

if __name__ == "__main__":
    app.run(debug=True)
