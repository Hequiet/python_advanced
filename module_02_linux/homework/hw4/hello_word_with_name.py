"""
Реализуйте endpoint /hello-world/<имя>, который возвращает строку «Привет, <имя>. Хорошей пятницы!».
Вместо хорошей пятницы endpoint должен уметь желать хорошего дня недели в целом, на русском языке.

Пример запроса, сделанного в субботу:

/hello-world/Саша  →  Привет, Саша. Хорошей субботы!
"""

from flask import Flask
from datetime import datetime

app = Flask(__name__)

weekdays_tuple = ('понедельника', 'вторника', 'среды', 'четверга', 'пятницы', 'субботы', 'воскресенья')
weekday = datetime.today().weekday()
weekdays_numb = (0, 1, 3, 6)

@app.route('/hello-world/<name>')
def hello_world(name):
    if weekday in weekdays_numb:
        return f'Привет {name}! Хорошего {weekdays_tuple[weekday]}'
    else:
        return f'Привет {name}! Хорошей {weekdays_tuple[weekday]}'



if __name__ == '__main__':
    app.run(debug=True)
