import sqlite3


def record_counter(cursor: sqlite3) -> None:
    '''
    Функция считающая кол-во записей в таблицах
    '''
    print('Задание 1:')
    for numb in range(1, 4):
        cursor.execute(f"SELECT COUNT('id') FROM `table_{numb}`")
        result = cursor.fetchall()[0][0]
        print(f'\tКоличество записей в table_{numb}: {result}')


def unique_entries(cursor: sqlite3) -> None:
    '''
    Функция считающая кол-во уникальных записей в table_1
    '''
    print('\nЗадание 2:')
    cursor.execute(f"SELECT COUNT(DISTINCT(id)) FROM `table_1`")
    result = cursor.fetchall()[0][0]
    print(f'\tКоличество уникальных записей в table_1: {result}')


def intersect_records(cursor: sqlite3) -> None:
    '''
    Функция считающая кол-во пересекающихся записей в table_1 и table_2
    '''
    print('\nЗадание 3:')
    cursor.execute(f"SELECT COUNT(*) FROM (SELECT value FROM table_1 t INTERSECT SELECT value FROM table_2 t2 )")
    result = cursor.fetchall()[0][0]
    print(f'\tКоличество пересекающихся записей в table_1 и table_2: {result}')


def triple_intersection(cursor: sqlite3) -> None:
    '''
    Функция считающая пересечения table_1 в table_2 и table_3
    '''
    print('\nЗадание 4:')
    cursor.execute("SELECT COUNT(*) FROM "
                   "(SELECT value FROM "
                   "(SELECT value FROM table_1 t INTERSECT SELECT value FROM table_2 t2) "
                   "INTERSECT "
                   "SELECT value FROM "
                   "(SELECT value FROM table_1 t INTERSECT SELECT value FROM table_3 t3))")
    result = cursor.fetchall()[0][0]
    print(f'\tКоличество пересекающихся записей table_1 в table_2 и table_3: {result}')


if __name__ == '__main__':
    with sqlite3.connect("hw_3_database.db") as conn:
        cursor = conn.cursor()
        print(cursor)
        record_counter(cursor)
        unique_entries(cursor)
        intersect_records(cursor)
        triple_intersection(cursor)
