import datetime
import os
import random
import re
from flask import Flask

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
BOOK_FILE = os.path.join(BASE_DIR, 'war_and_peace.txt')
cars_list = ['Chevrolet', 'Renault', 'Ford', 'Lada']
cats_list = ['корниш-рекс', 'русская голубая', 'шотландская вислоухая', 'мейн-кун', 'манчкин']
# TODO сделайте эти переменные константами (имя констант пишется прописными буквами). За одно помечать константы как
#  global в функциях не придется

counter_visits = 0  # TODO основной код программы должен располагаться после определения всех функций


@app.route('/hello_world')
def hello_function():
    return 'Hello_world!'


@app.route('/cars')
def cars_function():
    global cars_list
    cars = ', '.join(cars_list)
    return cars


@app.route('/cats')
def cat_function():
    global cats_list
    cats = random.choice(cats_list)
    return cats


@app.route('/get_time/now')
def now_time_function():
    current_time = datetime.datetime.now()
    return f'Точное время: {current_time}'


@app.route('/get_time/future')
def future_time_function():
    current_time_after_hour = datetime.datetime.now() + datetime.timedelta(hours= 1)
    return f'Точное время через час будет {current_time_after_hour}'


@app.route('/get_random_word')
def random_word_function():
    def open_book():
        global BOOK_FILE
        with open(BOOK_FILE, 'r', encoding='utf-8') as book:
            book_text = book.read()
            letter = random.choice(list(map(str, book_text.split())))

        return letter
    letter_without_symb = re.findall(pattern='\w{1,}', string=open_book())
    # TODO файл с книгой открывается при каждом обращении к endpoint-функции, что запрещено условием задачи. Введите ещё
    #  одну глобальную переменную и присвойте ей список слов в основном коде программы, а в этой функции только лишь
    #  делайте случайную выборку слова

    return ''.join(letter_without_symb)


@app.route('/counter')
def counter_function():
    global counter_visits
    counter_visits += 1
    return str(counter_visits)


if __name__ == '__main__':
    app.run(debug=True)
