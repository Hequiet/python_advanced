import random
import sqlite3
import logging
import time

logging.basicConfig(level='INFO')
logger: logging.Logger = logging.getLogger(__name__)


NAME_TEAM_SECOND = ['Сапог', 'Автомобиль', 'Жираф', 'Конь', 'Дом', 'Гантель', 'Бутыль']
NAME_TEAM_FIRST = ['Ржавый', 'Белый', 'Быстрый', 'Летящий', 'Стремительный', 'Красивый']
COUNTRY_NAME = ['RU', 'EU', 'UK', 'GR']
LEVEL_TEAM = ['Слабая', 'Средняя', 'Сильная']


def command_maker(num_lvl):
    logger.info(f'Собираем команды уровня {LEVEL_TEAM[num_lvl]}')
    help_list = list()
    for _ in range(32):
        help_list.append((f'{random.choice(NAME_TEAM_FIRST)} {random.choice(NAME_TEAM_SECOND)}',
                          random.choice(COUNTRY_NAME), LEVEL_TEAM[num_lvl]))
    return help_list


NAME_TEAM_STRONG = command_maker(2)
NAME_TEAM_MID = command_maker(1)
NAME_TEAM_WEAK = command_maker(0)


def generate_test_data(
        cursor: sqlite3.Cursor,
        number_of_groups: int
) -> None:
    logger.info('Чистим таблицы uefa_commands и uefa_draw')
    cursor.execute("DELETE FROM uefa_commands")
    cursor.execute("DELETE FROM uefa_draw")
    insert_command = ("INSERT INTO uefa_commands (command_name, command_country, command_level)"
                      " VALUES (?, ?, ?)")
    logger.info(f'Заполняем таблицу сильными командами')
    cursor.executemany(insert_command, (NAME_TEAM_STRONG))
    logger.info(f'Заполняем таблицу средними командами')
    cursor.executemany(insert_command, (NAME_TEAM_MID))
    logger.info(f'Заполняем таблицу слабыми командами')
    cursor.executemany(insert_command, (NAME_TEAM_WEAK))

    for group_numb in range(1, number_of_groups + 1):
        group = list()
        lvl_list = [0, 1, 1, 2]
        for i in lvl_list:
            logger.info(f'Производим выборку {LEVEL_TEAM[i]} команды')
            cursor.execute(f"""
                            SELECT command_number FROM uefa_commands WHERE command_level = "{LEVEL_TEAM[i]}"
                             ORDER BY random() LIMIT 1
                            """)
            team = cursor.fetchone()
            logger.info(f'Добавляем ячейке с уровнем игры подпись "-Занятая"')
            cursor.execute(f"""
            UPDATE uefa_commands SET command_level = '{LEVEL_TEAM[i]}-Занятая' WHERE command_number = {team[0]}
            """)
            logger.info('Добавляем в список')
            data = (group_numb,)
            data = data + team
            group.append(data)
        logger.info('Вставляем список групп в таблицу uefa_draw')
        cursor.executemany(f"""
        INSERT INTO uefa_draw (group_number, command_number) VALUES (?, ?)
        """, group)


if __name__ == '__main__':
    time.sleep(1)
    number_of_groups: int = int(input('Введите количество групп (от 4 до 16): '))
    with sqlite3.connect('../homework.db') as conn:
        cursor: sqlite3.Cursor = conn.cursor()
        generate_test_data(cursor, number_of_groups)
        conn.commit()
