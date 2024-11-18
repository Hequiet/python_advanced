import threading
import time
import logging
from datetime import datetime
from typing import List
import requests

logging.basicConfig(
    filename='log_time.log', filemode='w',
    format='%(threadName)s %(message)s',
    level=logging.INFO
)
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

"""
Здесь немного не понял задачу. Необходимо что б штамп был один и тот же в логах для одного потока, но тогда 
и время будет статично. Или штамп поменялся и меняется время? В общем я не сильно понял задание. Сделал 3 варианта
"""

def with_static_stamp_time_dynamic(stamp):
    time_to_work = 5
    timeout = time.time() + time_to_work
    req = requests.get(f'http://127.0.0.1:8080/timestamp/{str(stamp)}')
    logger.info(f'{stamp} {req.text}')
    while True:
        time_dynamic = datetime.now().timestamp()
        req = requests.get(f'http://127.0.0.1:8080/timestamp/{str(time_dynamic)}')
        logger.info(f'{stamp} {req.text}')
        if timeout < time.time():
            break
        time.sleep(1)

def with_static_stamp(numb):
    time_to_work = 5
    timeout = time.time() + time_to_work
    while True:
        req = requests.get(f'http://127.0.0.1:8080/timestamp/{str(numb)}')
        logger.info(f'{numb} {req.text}')
        if timeout < time.time():
            break
        time.sleep(1)

def stamp_in_def():
    time_to_work = 5
    timeout = time.time() + time_to_work
    while True:
        stamp = datetime.now().timestamp()
        req = requests.get(f'http://127.0.0.1:8080/timestamp/{str(stamp)}')
        logger.info(f'{stamp} {req.text}')
        # TODO Сейчас записи пишут в лог (в файл) каждый раз при поступлении новой записи, а это противоречит заданию.
        #  Воркер пусть складывает всё в очередь (это специальный объект класса Queue из библиотеки multiproceccing). После
        #  завершения работы всех воркеров надо ОДИН раз записать всё, что накоплено в очереди в файл лога.

        if timeout < time.time():
            break
        time.sleep(1)


if __name__ == '__main__':
    threads: List[threading.Thread] = []
    for _ in range(10):
        stamp = datetime.now().timestamp()
        thread = threading.Thread(target=stamp_in_def, args=())
        # thread = threading.Thread(target=with_static_stamp, args=(stamp,)) # Запуск функции для статичных штампов
        # thread = threading.Thread(target=with_static_stamp_time_dynamic, args=(stamp,)) # Запуск динамического времени
        thread.start()
        time.sleep(1)
        threads.append(thread)

    for thread in threads:
        thread.join()
