import sqlite3
from typing import Any, Optional, List

DATA: List[dict] = [
    {'id': 0, 'title': 'A Byte of Python', 'author': 'Swaroop C. H.'},
    {'id': 1, 'title': 'Moby-Dick; or, The Whale', 'author': 'Herman Melville'},
    {'id': 3, 'title': 'War and Peace', 'author': 'Leo Tolstoy'},
]


class Book:

    def __init__(self, id: int, title: str, author: str, count: int) -> None:
        self.id: int = id
        self.title: str = title
        self.author: str = author
        self.count: int = count

    def __getitem__(self, item: str) -> Any:
        return getattr(self, item)


def init_db(initial_records: List[dict]) -> None:
    with sqlite3.connect('table_books.db') as conn:
        cursor: sqlite3.Cursor = conn.cursor()
        cursor.execute(
            """
            SELECT name FROM sqlite_master
            WHERE type='table' AND name='table_books'; 
            """
        )
        exists: Optional[tuple[str,]] = cursor.fetchone()
        # now in `exist` we have tuple with table name if table really exists in DB
        if not exists:
            cursor.executescript(
                """
                CREATE TABLE `table_books` (
                    id INTEGER PRIMARY KEY AUTOINCREMENT, 
                    title TEXT, 
                    author TEXT 
                )
                """
            )
            cursor.executemany(
                """
                INSERT INTO `table_books`
                (title, author) VALUES (?, ?)
                """,
                [
                    (item['title'], item['author'])
                    for item in initial_records
                ]
            )


def get_all_books() -> List[Book]:
    count_up(get_all_books.__name__, name=None)
    with sqlite3.connect('table_books.db') as conn:
        cursor: sqlite3.Cursor = conn.cursor()
        cursor.execute(
            """
            SELECT id, author, title, count from `table_books`
            """
        )

        return [Book(*row) for row in cursor.fetchall()]


def add_book(title: str, author: str) -> None:
    with sqlite3.connect('table_books.db') as conn:
        cursor: sqlite3.Cursor = conn.cursor()
        cursor.execute("""
        INSERT INTO 'table_books' (title, author)
        VALUES (?, ?)
        """, (title, author))


def search(author) -> List[Book]:
    with sqlite3.connect('table_books.db') as conn:
        count_up(search.__name__, author)
        cursor: sqlite3.Cursor = conn.cursor()
        cursor.execute(f"""
        SELECT id, title, author, count FROM 'table_books'
        WHERE author LIKE '%{author}%'
        """)
        return [Book(*row) for row in cursor.fetchall()]


def search_id(id_book):
    with sqlite3.connect('table_books.db') as conn:
        cursor: sqlite3.Cursor = conn.cursor()
        cursor.execute("""
        SELECT name FROM pragma_table_info('table_books')
        """)
        res = cursor.fetchall()
        if ('description',) not in res:
            cursor.execute("""
            ALTER TABLE table_books ADD COLUMN description TEXT;
            """)
        cursor.execute(f"""
        SELECT description, count FROM table_books WHERE id LIKE '%{id_book}%'
        """)
        ret = cursor.fetchone()
        return ret



def search_count():
    with sqlite3.connect('table_books.db') as conn:
        cursor: sqlite3.Cursor = conn.cursor()
        cursor.execute("""
        SELECT name FROM pragma_table_info('table_books')
        """)
        res = cursor.fetchall()
        if ('count',) not in res:
            cursor.execute("""
            ALTER TABLE table_books ADD COLUMN count INTEGER NOT NULL DEFAULT 0;
            """)


def count_up(fromm, name):
    with sqlite3.connect('table_books.db') as conn:
        cursor: sqlite3.Cursor = conn.cursor()
        if fromm == "get_all_books":
            cursor.execute("""
            UPDATE table_books SET count = count + 1
            """)
        elif fromm == "search":
            cursor.execute(f"""
            UPDATE table_books SET count = count + 1
            WHERE author LIKE ?
            """, (name,))
