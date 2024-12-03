import sqlite3
import datetime
import logging

logging.basicConfig(level="DEBUG")
logger: logging.Logger = logging.getLogger(__name__)

WEEK = {
    0: 'футбол',
    1: 'хоккей',
    2: 'шахматы',
    3: 'SUP сёрфинг',
    4: 'бокс',
    5: 'Dota2',
    6: 'шах-бокс'
}


def week_get(week_day):
    logger.debug("Составляем список всех дат в году которые являются нужной нам неделей")
    date = list()
    start = datetime.datetime(2020, 1, 1)
    stop = datetime.datetime(2020, 12, 31)
    while start < stop:
        if start.weekday() == week_day:
            date.append((start.strftime('%Y-%m-%d'),))
        start += datetime.timedelta(days=1)
    return date


def update_work_schedule(cursor: sqlite3.Cursor) -> None:
    for week_day in range(0, 7):
        logger.debug(f'Начинаем цикл для {week_day + 1} дня недели')
        date = week_get(week_day)
        for day in date:
            logger.debug('Составляем список кортежей со спортом и id работников по необходимой дате')
            cursor.execute("""
            SELECT preferable_sport, id
            FROM table_friendship_employees WHERE id IN
            (SELECT employee_id FROM table_friendship_schedule WHERE date = (?))
        """, day)
            people = cursor.fetchall()
            logger.debug('Перебираем людей в списке')
            for i in people:
                data = day[0].split('-')
                c = datetime.datetime(int(data[0]), int(data[1]), int(data[2])).weekday()
                if i[0] == WEEK[c]:
                    logger.debug('Убираем человека т.к. он не подошел по спорту')
                    print(i)
                    cursor.execute(f"""
                    UPDATE table_friendship_schedule
                    SET employee_id =
                            (SELECT id
                             FROM table_friendship_employees
                             WHERE preferable_sport <> '{WEEK[c]}' ORDER BY random() LIMIT 1)
                    WHERE date = '{day[0]}' and employee_id = {i[1]}
                    """)


if __name__ == '__main__':
    with sqlite3.connect('../homework.db') as conn:
        cursor: sqlite3.Cursor = conn.cursor()
        update_work_schedule(cursor)
        conn.commit()
