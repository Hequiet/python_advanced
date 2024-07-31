"""
Реализуйте приложение для учёта финансов, умеющее запоминать, сколько денег было потрачено за день,
а также показывать затраты за отдельный месяц и за целый год.

В программе должно быть три endpoints:

/add/<date>/<int:number> — сохранение информации о совершённой в рублях трате за какой-то день;
/calculate/<int:year> — получение суммарных трат за указанный год;
/calculate/<int:year>/<int:month> — получение суммарных трат за указанные год и месяц.

Дата для /add/ передаётся в формате YYYYMMDD, где YYYY — год, MM — месяц (от 1 до 12), DD — число (от 01 до 31).
Гарантируется, что переданная дата имеет такой формат и она корректна (никаких 31 февраля).
"""

from flask import Flask
import datetime
app = Flask(__name__)

storage = {}


@app.route("/add/<date>/<int:number>")
def add(date: str, number: int) -> str:
    """
    Функция добавления затрат денег по дате
    :param date: Дата в формате YYYYMMDD
    :param number: Число затрат за месяц
    :return: Ответ запомнилась ли дата или ошибка формата даты
    """
    year: int = int(date[:4])
    month: int = int(date[4:6])
    day: int = int(date[6:])
    total: str = 'total'
    formated_data: str = f'{year}-{month}-{day}'
    try:
        datetime.datetime.strptime(formated_data, "%Y-%m-%d")
        storage.setdefault(year, {}).setdefault(total, 0)
        storage[year][total] += number
        storage.setdefault(year, {}).setdefault(month, {})
        storage[year][month] = number
        return str(storage)
    except ValueError:
        return 'Неверная дата'


@app.route("/calculate/<int:year>")
def calculate_year(year: int) -> str:
    """
    Функция возвращающая итоговую сумму за нужный год.
    :param year: Год указаный пользователем
    :return: Значение итоговой суммы за год
    """
    # try:
    return f'Итоговая сумма за <i>{year}</i> год: <i>{str(storage[year]['total'])}</i> рублей'
    # except KeyError:
    #     return 'В этом году небыло затрат'



@app.route("/calculate/<int:year>/<int:month>")
def calculate_month(year: int, month: int) -> str:
    """
    Функция возвращающая траты за определенный месяц определенного года
    :param year: Необходимый год
    :param month: Необходимый месяц
    :return: Затраты в месяце
    """
    try:
        return f'За <i>{month}</i> месяц <i>{year}</i> года потрачено: <i>{str(storage[year][month])}</i> рублей'
    except KeyError:
        return 'В этом месяце небыло затрат'

if __name__ == "__main__":
    app.run(debug=True)
