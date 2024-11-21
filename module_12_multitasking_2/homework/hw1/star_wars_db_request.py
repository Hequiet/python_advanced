import time
import sqlite3
import random
import logging
from multiprocessing.pool import ThreadPool
from typing import List, Tuple
from multiprocessing import Pool, cpu_count
import requests


logging.basicConfig(level='INFO')
logger: logging.Logger = logging.getLogger(__name__)



BASE_URL = 'https://swapi.dev/'


def get_person(numb_person):
    if requests.get(BASE_URL).status_code == 200:
        try:
            response = requests.get(f'{BASE_URL}api/people/{numb_person}').json()
            # TODO Всё же не поняли. В строке выше сразу из результата запроса пытаетесь получить некие json-данные, но
            #  ведь именно этот запрос и может не сработать (вернуть 404, 500 или ещё что-то). Поэтому сначала делаем
            #  запрос, потом смотрит на код ответа, и если он 200, то только после этого извлекаем из него данные.
            person = (response['name'], numb_person, response['birth_year'], response['gender'])
            return person
        except KeyError:
            person = ('Ошибка ключа', numb_person, 'Ошибка ключа', 'Ошибка ключа')
            return person
    else:
        return 'Нет подключения', 200


def db_write(cursor, persons, name) -> None:
    """
    Функция записывающая запрос в базу данных
    :param cursor: объект курсора
    :param i: номер персонажа в API
    :param name: название таблицы для заполнения
    """
    for person in persons:
        cursor.execute(f'INSERT INTO {name} (name, id_url, bith_day, gender) VALUES (?, ?, ?, ?)',
                       person)


def star_wars_pool() -> List[Tuple[str, int, str, str]]:
    with Pool(processes=cpu_count()) as pool:
        start: float = time.time()
        random_people: List[int] = [random.randint(1, 50) for numb in range(20)]
        logger.info('Запускаю добавление через Pool')
        result = pool.map(get_person, random_people)
        logger.info(f'Время работы Pool: {round(time.time() - start, 2)} секунд')
    return result


def star_wars_threadpool() -> list[tuple[str, int, str, str]]:
    with ThreadPool(processes=cpu_count()) as threadpool:
        start: float = time.time()
        random_people: List[int] = [random.randint(1, 50) for numb in range(20)]
        logger.info('Запускаю добавление через ThreadPool')
        result = threadpool.map(get_person, random_people)
        logger.info(f'Время работы ThreadPool: {round(time.time() - start, 2)} секунд')
    return result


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
                        CREATE TABLE IF NOT EXISTS People_threadpool (
                        id INTEGER PRIMARY KEY,
                        id_url INTEGER NOT NULL, 
                        name TEXT NOT NULL,
                        bith_day TEXT NOT NULL,
                        gender TEXT NOT NULL
                        )
                        '''
                       )
        cursor.execute(f'DELETE FROM People')
        cursor.execute(f'DELETE FROM People_threadpool')
        persons = star_wars_pool()
        db_write(cursor, persons, 'People')
        persons_thread = star_wars_threadpool()
        db_write(cursor, persons_thread, 'People_threadpool')
