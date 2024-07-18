"""
Реализуйте endpoint /hello-world/<имя>, который возвращает строку «Привет, <имя>. Хорошей пятницы!».
Вместо хорошей пятницы endpoint должен уметь желать хорошего дня недели в целом, на русском языке.

Пример запроса, сделанного в субботу:

/hello-world/Саша  →  Привет, Саша. Хорошей субботы!
"""

from flask import Flask
from datetime import datetime

WEEKDAYS_TUPLE = ('понедельника', 'вторника', 'среды', 'четверга', 'пятницы', 'субботы', 'воскресенья')

app = Flask(__name__)




@app.route('/hello-world/<name>')
def hello_world(name):
    weekday = datetime.today().weekday()
    weekdays_numb = (0, 1, 3, 6)
    if weekday in weekdays_numb:
        return f'Привет {name}! Хорошего {WEEKDAYS_TUPLE[weekday]}'
    else:
        return f'Привет {name}! Хорошей {WEEKDAYS_TUPLE[weekday]}'



if __name__ == '__main__':
    app.run(debug=True)
