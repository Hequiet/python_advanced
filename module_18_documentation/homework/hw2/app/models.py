import json
import sqlite3
from dataclasses import dataclass
from typing import Optional, Union, List, Dict

DATA = [
    {'id': 0, 'title': 'A Byte of Python', 'author': 1},
    {'id': 1, 'title': 'Moby-Dick; or, The Whale', 'author': 2},
    {'id': 3, 'title': 'War and Peace', 'author': 3},
]

AUTHOR_NAME = [
    {'id': 0, 'first_name': 'Chitlur', 'last_name': 'Swaroop', 'middle_name': None},
    {'id': 1, 'first_name': 'Herman', 'last_name': 'Melville', 'middle_name': None},
    {'id': 2, 'first_name': 'Leo', 'last_name': 'Tolstoy', 'middle_name': 'Nikolaevich'}
]

DATABASE_NAME = 'table_books.db'
BOOKS_TABLE_NAME = 'books'
AUTHOR_TABLE_NAME = 'author'


@dataclass
class Book:
    title: str
    author: int
    id: Optional[int] = None

    def __getitem__(self, item: str) -> Union[int, str]:
        return getattr(self, item)


@dataclass
class AuthorName:
    first_name: str
    last_name: str
    middle_name: str = None
    author_id: Optional[int] = None

    def __getitem__(self, item: str) -> Union[int, str]:
        return getattr(self, item)


@dataclass
class BookByAuthor:
    id_book: int
    id_author: int
    title: str
    first_name: str
    last_name: str
    middle_name: str = None

    def __getitem__(self, item: str) -> Union[int, str]:
        return getattr(self, item)


@dataclass
class BookPatch:
    title: str = None
    author: int = None
    id: Optional[int] = None

    def __getitem__(self, item: str) -> Union[int, str]:
        return getattr(self, item)


def init_db(initial_records: List[Dict], initial_autor: List[Dict]) -> None:
    with sqlite3.connect(DATABASE_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute(f"""
            SELECT name FROM sqlite_master
            WHERE type='table' AND name='{AUTHOR_TABLE_NAME}';
        """)
        exists = cursor.fetchone()
        if not exists:

            cursor.executescript(
                f"""
                                CREATE TABLE `{AUTHOR_TABLE_NAME}`(
                                    id INTEGER PRIMARY KEY AUTOINCREMENT, 
                                    first_name TEXT NOT NULL,
                                    last_name TEXT NOT NULL,
                                    middle_name TEXT
                                );
                                """
            )
            cursor.executemany(
                f"""
                                INSERT INTO `{AUTHOR_TABLE_NAME}`
                                (first_name, last_name, middle_name) VALUES (?, ?, ?)
                                """,
                [
                    (item['first_name'], item['last_name'], item['middle_name'])
                    for item in initial_autor
                ]
            )
            cursor.execute(
                f"""
                SELECT name FROM sqlite_master
                WHERE type='table' AND name='{BOOKS_TABLE_NAME}';
                """
            )
            exists = cursor.fetchone()
            if not exists:
                cursor.executescript(
                    f"""
                    CREATE TABLE `{BOOKS_TABLE_NAME}`(
                        id INTEGER PRIMARY KEY AUTOINCREMENT, 
                        title TEXT,
                        author INTEGER REFERENCES {AUTHOR_TABLE_NAME} (id) ON DELETE CASCADE
                    );
                    """
                )
                cursor.executemany(
                    f"""
                    INSERT INTO `{BOOKS_TABLE_NAME}`
                    (title, author) VALUES (?, ?)
                    """,
                    [
                        (item['title'], item['author'])
                        for item in initial_records
                    ]
                )


def _get_book_obj_from_row(row: tuple) -> Book:
    return Book(id=row[0], title=row[1], author=row[2])


def get_all_books() -> list[Book]:
    with sqlite3.connect(DATABASE_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute(f'SELECT * FROM `{BOOKS_TABLE_NAME}`')
        all_books = cursor.fetchall()
        return [_get_book_obj_from_row(row) for row in all_books]


def _get_author_obj_from_row(row: tuple) -> AuthorName:
    return AuthorName(author_id=row[0], first_name=row[1], last_name=row[2], middle_name=row[3])


def _get_book_by_author_from_row(row: tuple) -> BookByAuthor:
    return BookByAuthor(id_book=row[0], title=row[1], first_name=row[2],
                        middle_name=row[3], last_name=row[4], id_author=row[5])


def get_all_authors() -> list[AuthorName]:
    with sqlite3.connect(DATABASE_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute(f'SELECT * FROM `{AUTHOR_TABLE_NAME}`')
        all_authors = cursor.fetchall()
        return [_get_author_obj_from_row(row) for row in all_authors]


def add_book(book: Book) -> Book:
    with sqlite3.connect(DATABASE_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute(
            f"""
            INSERT INTO `{BOOKS_TABLE_NAME}` 
            (title, author) VALUES (?, ?)
            """,
            (book.title, book.author)
        )
        book.id = cursor.lastrowid
        return book


def add_author(author: AuthorName) -> AuthorName:
    with sqlite3.connect(DATABASE_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute(
            f"""
            INSERT INTO `{AUTHOR_TABLE_NAME}` 
            (first_name, last_name, middle_name) VALUES (?, ?, ?)
            """,
            (author.first_name, author.last_name, author.middle_name)
        )
        author.author_id = cursor.lastrowid
        return author


def get_book_by_id(book_id: int) -> Optional[Book]:
    with sqlite3.connect(DATABASE_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute(
            f"""
            SELECT * FROM `{BOOKS_TABLE_NAME}` WHERE id = ?
            """,
            (book_id,)
        )
        book = cursor.fetchone()
        if book:
            return _get_book_obj_from_row(book)


def update_book_by_id(book: Book) -> None:
    with sqlite3.connect(DATABASE_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute(
            f"""
            UPDATE {BOOKS_TABLE_NAME}
            SET title = ?, author = ?
            WHERE id = ?
            """,
            (book.title, book.author, book.id)
        )
        conn.commit()


def update_book_by_id_patch(book: dict) -> None:
    with sqlite3.connect(DATABASE_NAME) as conn:
        cursor = conn.cursor()
        for key, values in book.items():
            if values is not None:
                cursor.execute(
                    f"""
                    UPDATE {BOOKS_TABLE_NAME}
                    SET {key} = ?
                    WHERE id = ?
                    """,
                    (values, book['id'])
                )
        conn.commit()

def delete_book_by_id(book_id: int) -> None:
    with sqlite3.connect(DATABASE_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute(
            f"""
            DELETE FROM {BOOKS_TABLE_NAME}
            WHERE id = ?
            """,
            (book_id,)
        )
        conn.commit()


def get_book_by_title(book_title: str) -> Optional[Book]:
    with sqlite3.connect(DATABASE_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute(
            f"""
            SELECT * FROM `{BOOKS_TABLE_NAME}` WHERE title = ?
            """,
            (book_title,)
        )
        book = cursor.fetchone()
        if book:
            return _get_book_obj_from_row(book)


def get_author_by_id(author_id: int):
    with sqlite3.connect(DATABASE_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute(f"""
            SELECT b.id, b.title, a.first_name, a.middle_name, a.last_name, a.id FROM books b
            JOIN author a ON b.author = a.id
            WHERE b.author = ?
        """, (author_id,))
        author = cursor.fetchall()
        return [_get_book_by_author_from_row(row) for row in author]


def delete_author_by_id(author_id: int):
    with sqlite3.connect(DATABASE_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute("""
                    PRAGMA foreign_keys=1
                    """)
        cursor.execute(f"""
        DELETE FROM {AUTHOR_TABLE_NAME} WHERE id = ?
        """, (author_id,))
