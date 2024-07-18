"""
Удобно направлять результат выполнения команды напрямую в программу с помощью конвейера (pipe):

$ ls -l | python3 get_mean_size.py

Напишите функцию get_mean_size, которая на вход принимает результат выполнения команды ls -l,
а возвращает средний размер файла в каталоге.
"""

import sys


def get_mean_size(ls_output: list) -> str:
    """
    Функция для получения среднего веса файлов в каталоге, так же проводится проверка на
    наличние файлов
    :param ls_output: Список с даннымим файлов, в том числе и размером
    :return: Сумму размеров файлов деленную на их кол-во
    """
    if not ls_output:
        return 'Файлов нет или не удается получить их размер'
    else:
        data: int = 0
        count_iter: int = 0
        for elem in ls_output:
            data += int(elem.split()[4])
            count_iter += 1
        return f'Средний вес файлов: {round(data / count_iter, 2)} б.'


if __name__ == '__main__':
    lines: list = sys.stdin.readlines()[1:]
    mean_size: float = get_mean_size(lines)
    print(mean_size)
