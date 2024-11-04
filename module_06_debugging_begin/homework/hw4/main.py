"""
Ваш коллега, применив JsonAdapter из предыдущей задачи, сохранил логи работы его сайта за сутки
в файле skillbox_json_messages.log. Помогите ему собрать следующие данные:

1. Сколько было сообщений каждого уровня за сутки.
2. В какой час было больше всего логов.
3. Сколько логов уровня CRITICAL было в период с 05:00:00 по 05:20:00.
4. Сколько сообщений содержит слово dog.
5. Какое слово чаще всего встречалось в сообщениях уровня WARNING.
"""
import itertools
import json
import collections
import subprocess
from typing import Dict


def task1(log) -> Dict[str, int]:
    """
    1. Сколько было сообщений каждого уровня за сутки.
    @return: словарь вида {уровень: количество}
    """
    result_dict = {'DEBUG': 0, 'INFO': 0, 'WARNING': 0, 'ERROR': 0, 'CRITICAL': 0}
    for elem in log:
        result_dict[elem['level']] += 1
    return result_dict


def task2(log) -> int:
    """
    2. В какой час было больше всего логов.
    @return: час
    """
    hours = []
    for hour in log:
        hours.append(hour['time'][:2])

    count_hours = []
    sort_hours = []
    for k, g in itertools.groupby(hours):
        count_hours.append(len(list(g)))
        sort_hours.append(k)
    max_count = max(count_hours)
    return int(sort_hours[count_hours.index(max_count)])


def task3(log) -> int:
    """
    3. Сколько логов уровня CRITICAL было в период с 05:00:00 по 05:20:00.
    @return: количество логов
    """
    command_str = f"""grep -E '"level": "ERROR"' skillbox_json_messages.log | grep -E '"time": "05:[0-1][0-9]:[0-5][0-9]"' | grep '' -c"""
    result = subprocess.run(command_str, shell=True, stdout=subprocess.PIPE).stdout.decode()
    return int(result)


def task4(log) -> int:
    """
    4. Сколько сообщений содержат слово dog.
    @return: количество сообщений
    """
    command_str = f"""grep -E '"message": .+dog' skillbox_json_messages.log | grep '' -c"""
    result = subprocess.run(command_str, shell=True, stdout=subprocess.PIPE).stdout.decode()
    return int(result)


def task5(log) -> str:
    """
    5. Какое слово чаще всего встречалось в сообщениях уровня WARNING.
    @return: слово
    """
    messages = ''
    for elem in log:
        if elem['level'] == 'WARNING':
            messages += elem['message']
    most_common = collections.Counter(messages.split()).most_common(1)
    return most_common[0][0]


if __name__ == '__main__':
    tasks = (task1, task2, task3, task4, task5)
    log_list = list()
    with open('skillbox_json_messages.log', 'r', encoding='utf-8') as file:
        for line in file.readlines():
            log_list.append(json.loads(line))

    for i, task_fun in enumerate(tasks, 1):
        task_answer = task_fun(log_list)
        print(f'{i}. {task_answer}')
