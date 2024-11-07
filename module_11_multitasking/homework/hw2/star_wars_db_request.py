import time
import sqlite3
import random
import logging
import threading
from typing import List

logging.basicConfig(level='INFO')
logger: logging.Logger = logging.getLogger(__name__)

import requests

BASE_URL = 'https://swapi.dev/'


def db_write(cursor, i: int, name: str) -> None:
    """
    Функция записывающая запрос в базу данных
    :param cursor: объект курсора
    :param i: номер персонажа в API
    :param name: название таблицы для заполнения
    """
    try:
        response = requests.get(f'{BASE_URL}api/people/{i}').json()
        cursor.execute(f'INSERT INTO {name} (name, id_url, bith_day, gender) VALUES (?, ?, ?, ?)',
                       (response['name'], i, response['birth_year'], response['gender']))

    except KeyError:
        logger.error('Ошибка ключа')


def star_wars_sequential(cursor) -> None:
    """
    Функция добавляющая персонажей через последовательные запросы
    :param cursor: объект курсора
    """
    start: float = time.time()
    name_table: str = 'People'
    random_people: List[int] = [random.randint(1, 50) for numb in range(20)]
    logger.info('Запускаю добавление через последовательные запросы')
    for i in random_people:
        db_write(cursor, i, name_table)
    logger.info(f'Время работы: {round(time.time() - start, 2)} секунд')


def star_wars_stream(cursor) -> None:
    """
    Функция добавляющая персонажей через параллельные запросы
    :param cursor: объект курсора
    """
    start: float = time.time()
    threads: List[threading.Thread] = []
    name_table: str = 'People_stream'
    random_people: List[int] = [random.randint(1, 50) for numb in range(20)]
    logger.info('Запускаю добавление через параллельные запросы')
    for i in random_people:
        thread = threading.Thread(target=db_write, args=(cursor, i, name_table))
        thread.start()
        threads.append(thread)

    for thread in threads:
        thread.join()
    logger.info(f'Время работы: {round(time.time() - start, 2)} секунд')


if __name__ == '__main__':
    with sqlite3.connect('star_wars_db.db', check_same_thread=False) as conn:
        cursor = conn.cursor()
        cursor.execute('''
                        CREATE TABLE IF NOT EXISTS People (
                        id INTEGER PRIMARY KEY,
                        id_url INTEGER NOT NULL, 
                        name TEXT NOT NULL,
                        bith_day TEXT NOT NULL,
                        gender TEXT NOT NULL
                        )
                        '''
                       )
        cursor.execute('''
                        CREATE TABLE IF NOT EXISTS People_stream (
                        id INTEGER PRIMARY KEY,
                        id_url INTEGER NOT NULL, 
                        name TEXT NOT NULL,
                        bith_day TEXT NOT NULL,
                        gender TEXT NOT NULL
                        )
                        '''
                       )
        cursor.execute(f'DELETE FROM People')
        cursor.execute(f'DELETE FROM People_stream')
        star_wars_sequential(cursor)
        star_wars_stream(cursor)
