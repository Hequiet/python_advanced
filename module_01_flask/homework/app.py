import datetime
import os
import random
import re
from flask import Flask

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
BOOK_FILE = os.path.join(BASE_DIR, 'war_and_peace.txt')
CARS_LIST = ['Chevrolet', 'Renault', 'Ford', 'Lada']
CATS_LIST = ['корниш-рекс', 'русская голубая', 'шотландская вислоухая', 'мейн-кун', 'манчкин']


@app.route('/hello_world')
def hello_function():
    return 'Hello_world!'


@app.route('/cars')
def cars_function():
    cars = ', '.join(CARS_LIST)
    return cars


@app.route('/cats')
def cat_function():
    cats = random.choice(CATS_LIST)
    return cats


@app.route('/get_time/now')
def now_time_function():
    current_time = datetime.datetime.now()
    return f'Точное время: {current_time}'


@app.route('/get_time/future')
def future_time_function():
    current_time_after_hour = datetime.datetime.now() + datetime.timedelta(hours= 1)
    return f'Точное время через час будет {current_time_after_hour}'


def open_book():
    with open(BOOK_FILE, 'r', encoding='utf-8') as book:
        book_text = book.read()
        letter = list(map(str, book_text.split()))
    return letter


@app.route('/get_random_word')
def random_word_function():
    letter_without_symb = re.findall(pattern='\w{1,}', string=random.choice(word))
    return ''.join(letter_without_symb)


@app.route('/counter')
def counter_function():
    global counter_visits
    counter_visits += 1
    return str(counter_visits)


counter_visits = 0
word = open_book()

if __name__ == '__main__':
    app.run(debug=True)
