"""
Напишите GET-эндпоинт /ps, который принимает на вход аргументы командной строки,
а возвращает результат работы команды ps с этими аргументами.
Входные значения эндпоинт должен принимать в виде списка через аргумент arg.

Например, для исполнения команды ps aux запрос будет следующим:

/ps?arg=a&arg=u&arg=x
"""

import shlex
import subprocess
from typing import List
from flask import Flask, request
import re
import html

app = Flask(__name__)


@app.route("/ps", methods=["GET"])
def ps() -> str:
    '''
    Функция для получения результатов работы команды ps с пользовательскими аргументами
    '''
    args: List[str] = request.args.getlist('arg')
    args_str: str = ''.join(args)
    resist_args_str: str = shlex.quote(args_str)
    command = subprocess.run(['ps', resist_args_str], capture_output=True, text=True)
    result = command.stdout
    # TODO для корректного отображения текста в формате html надо заменять символы <, >, и ", используйте встроенный
    #  пакет html, функцию escape, иначе текст может отображаться не так как вы ожидаете, например часть текста
    #  отбрасывается или зачеркиваться т.д.
    return html.escape(f"<pre>{result}</pre>")


if __name__ == "__main__":
    app.run(debug=True)
