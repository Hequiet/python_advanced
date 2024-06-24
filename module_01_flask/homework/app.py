import datetime
import random
from flask import Flask

app = Flask(__name__)

cars_list = ['Chevrolet', 'Renault', 'Ford', 'Lada']
cats_list = ['корниш-рекс', 'русская голубая', 'шотландская вислоухая', 'мейн-кун', 'манчкин']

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


# @app.route('/get_random_word')
# def test_function():
#     pass
#
#
# @app.route('/counter')
# def test_function():
#     pass


if __name__ == '__main__':
    app.run(debug=True)
