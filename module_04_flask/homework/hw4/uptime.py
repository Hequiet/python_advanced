"""
Напишите GET-эндпоинт /uptime, который в ответ на запрос будет выводить строку вида f"Current uptime is {UPTIME}",
где UPTIME — uptime системы (показатель того, как долго текущая система не перезагружалась).

Сделать это можно с помощью команды uptime.
"""
import subprocess

from flask import Flask

app = Flask(__name__)


@app.route("/uptime", methods=['GET'])
def uptime() -> str:
    '''
    Функция вызывающая UPTIME и возвращающая время работы ос
    :return: время работы системы
    '''
    boot_sys = subprocess.run(['uptime', '-p'], capture_output=True, text=True)
    uptime = boot_sys.stdout
    return f"Current uptime is {uptime}"


if __name__ == '__main__':
    app.run(debug=True)
