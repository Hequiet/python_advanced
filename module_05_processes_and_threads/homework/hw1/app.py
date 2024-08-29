"""
Консольная утилита lsof (List Open Files) выводит информацию о том, какие файлы используют какие-либо процессы.
Эта команда может рассказать много интересного, так как в Unix-подобных системах всё является файлом.

Но нам пока нужна лишь одна из её возможностей.
Запуск lsof -i :port выдаст список процессов, занимающих введённый порт.
Например, lsof -i :5000.

Как мы с вами выяснили, наш сервер отказывается запускаться, если кто-то занял его порт. Напишите функцию,
которая на вход принимает порт и запускает по нему сервер. Если порт будет занят,
она должна найти процесс по этому порту, завершить его и попытаться запустить сервер ещё раз.
"""
import getpass
import os
import re
import signal
import subprocess
from typing import List
import shlex
from flask import Flask

app = Flask(__name__)


def get_pids(port: int) -> List[int]:
    """
    Возвращает список PID процессов, занимающих переданный порт
    @param port: порт
    @return: список PID процессов, занимающих порт
    """
    if not isinstance(port, int):
        raise ValueError
    command = 'lsof -i :5000'
    pids: List[int] = []
    res = subprocess.run(shlex.split(command), capture_output=True, text=True)
    list_pid: str = res.stdout
    if list_pid != '':
        find_pid = re.search(r'\d{4} ' + getpass.getuser(), list_pid)
        # TODO не верно, надо брать число целиком - всё значение ячейки из второй колонки, а не только 4 числа
        pids.append(int(find_pid.group()[:4]))
        return pids
    else:
        return pids


def free_port(port: int) -> None:
    """
    Завершает процессы, занимающие переданный порт
    @param port: порт
    """
    pids: List[int] = get_pids(port)
    if len(pids) == 0:
        print('Нет занятых портов')
    else:
        print(f'Убиваем процесс номер {pids[0]}')
        x = pids[0]
        os.kill(x, signal.SIGKILL)
        subprocess.run(['sleep', '1'])


def run(port: int) -> None:
    """
    Запускает flask-приложение по переданному порту.
    Если порт занят каким-либо процессом, завершает его.
    @param port: порт
    """
    free_port(port)
    app.run(port=port)


if __name__ == '__main__':
    run(5000)
