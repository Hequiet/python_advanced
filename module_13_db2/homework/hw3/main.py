import datetime
import sqlite3


def log_bird(
        cursor: sqlite3.Cursor,
        bird_name: str,
        date_time: str,
) -> None:
    cursor.execute('''
                            CREATE TABLE IF NOT EXISTS table_bird (
                            id INTEGER PRIMARY KEY, 
                            name TEXT NOT NULL,
                            time INTEGER NOT NULL
                            )
                            '''
                   )
    cursor.execute("""
        INSERT INTO table_bird(name, time) VALUES (?, ?) 
    """, (bird_name, date_time), )


def check_if_such_bird_already_seen(
        cursor: sqlite3.Cursor,
        bird_name: str
) -> bool:
    res = cursor.execute("""
    SELECT count(name) 
    FROM table_bird
    WHERE name = ?
    """, (bird_name,))
    bool_res, *_ = res.fetchone()
    if bool_res >= 2:
        cursor.execute("""
        DELETE FROM table_bird WHERE time = (SELECT time
                                                FROM table_bird
                                                WHERE name = ?
                                                ORDER BY time DESC LIMIT 1
                                                )
        """, (bird_name,))
        return True
    else:
        return False


if __name__ == "__main__":
    print("Программа помощи ЮНатам v0.1")
    name: str = input("Пожалуйста введите имя птицы\n> ").lower()
    count_str: str = input("Сколько птиц вы увидели?\n> ")
    count: int = int(count_str)
    right_now: str = datetime.datetime.utcnow().isoformat()

    with sqlite3.connect("../homework.db") as connection:
        cursor: sqlite3.Cursor = connection.cursor()
        log_bird(cursor, name, right_now)

        if check_if_such_bird_already_seen(cursor, name):
            print("Такую птицу мы уже наблюдали!")
