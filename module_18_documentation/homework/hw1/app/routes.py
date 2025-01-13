import inspect
import json
import os

from flask import Flask, request
from apispec.ext.marshmallow import MarshmallowPlugin
from apispec_webframeworks.flask import FlaskPlugin
from flasgger import APISpec, Swagger
from flask_restx import Api, Resource, abort
from marshmallow import ValidationError
from flasgger import swag_from

from models import (
    DATA,
    Book,
    BookPatch,
    AUTHOR_NAME,
    get_all_books,
    get_all_authors,
    get_author_by_id,
    init_db,
    add_book,
    get_book_by_id,
    delete_book_by_id,
    delete_author_by_id,
    update_book_by_id,
    update_book_by_id_patch,
    add_author
)

from schemas import BookSchema, AuthorSchema, BookByAuthorSchema, BookPatchSchema

app = Flask(__name__)
api = Api(app)

spec = APISpec(
    title='BooksList',
    version='1.0.0',
    openapi_version='2.0',
    plugins=[
        FlaskPlugin(),
        MarshmallowPlugin(),
    ],
)

swagger = Swagger(app)


def swag_from_json(path: str):
    def resolve_path(function, filepath):
        try:
            from pathlib import Path
            if isinstance(filepath, Path):
                filepath = str(filepath)
        except ImportError:
            pass
        if not filepath.startswith('/'):
            if not hasattr(function, 'root_path'):
                function.root_path = get_root_path(function)
            res = os.path.join(function.root_path, filepath)
            return res
        return filepath

    def get_root_path(obj):
        """
        Get file path for object and returns its dirname
        """
        try:
            filename = os.path.abspath(obj.__globals__['__file__'])
        except (KeyError, AttributeError):
            if getattr(obj, '__wrapped__', None):
                # decorator package has been used in view
                return get_root_path(obj.__wrapped__)
            filename = inspect.getfile(obj)
        return os.path.dirname(filename)

    def decorator(func):
        with open(resolve_path(func, path), 'r') as f:
            return swag_from(json.loads(f.read()))(func)

    return decorator


class BookList(Resource):
    @swag_from('api_spec/book_get.yml')
    def get(self) -> tuple[list[dict], int]:
        """
        Метод для получения списка книг
        :return:Список словарей книг
        """
        schema = BookSchema()
        return schema.dump(get_all_books(), many=True), 200

    @swag_from('api_spec/book_post.yml')
    def post(self) -> tuple[dict, int]:
        """
        Метод для добавления книги. Данные передаются в формате {"title": str, "author": int}
        :return: Словарь книги
        """
        data = request.json
        schema = BookSchema()
        try:
            book = schema.load(data)
        except ValidationError as exc:
            return exc.messages, 400

        book = add_book(book)
        return schema.dump(book), 201


class AuthorList(Resource):
    @swag_from_json('api_spec/api_spec_json/get.json')
    def get(self) -> tuple[list[dict], int]:
        """
        Метод для получения списка авторов
        :return: Список словарей с ФИО автора и его ID
        """
        schema = AuthorSchema()
        return schema.dump(get_all_authors(), many=True), 200

    @swag_from_json('api_spec/api_spec_json/post.json')
    def post(self) -> tuple[dict, int]:
        """
        Метод для добавления автора. Данные проверяются на правильность записи
        :return: Список со словарем автора
        """
        data = request.json
        schema = AuthorSchema()
        try:
            author = schema.load(data)
        except ValidationError as exc:
            return exc.messages, 400
        author = add_author(author)
        return schema.dump(author), 201


class BookEditor(Resource):
    @swag_from('api_spec/book_id_get.yml')
    def get(self, id_book) -> tuple[dict, int]:
        """
        Метод для получения информации по книге
        :param id_book: ID книги
        :return: Список со словарем книги
        """
        schema = BookSchema()
        return schema.dump(get_book_by_id(id_book)), 200

    @swag_from('api_spec/book_id_put.yml')
    def put(self, id_book) -> tuple[dict, int]:

        """
        Метод для обновления книги. Сначала проверяет наличие книги в БД и при ее отсутствии выводит ошибку 409.
        Иначе обновляет данные переданные в формате {"title": str, "author": int}
        :param id_book: ID книги
        :return: Словарь с ошибкой либо с успешным обновлением
        """
        data = request.json
        book = Book(id=id_book, title=data['title'], author=data['author'])
        if get_book_by_id(id_book) is None:
            return abort(409, Key_error=f'book id={id_book} not found.'
                                        f'Check the book list and enter the existing book identification number')
        else:
            update_book_by_id(book)
            return {'success': 'book updated'}, 201

    @swag_from('api_spec/book_id_del.yml')
    def delete(self, id_book) -> tuple[dict, int]:
        """
        Метод для удаления книги. Сначала проверяет наличие книги в БД и при ее отсутствии выводит ошибку 409.
        Иначе удаляет книгу из БД
        :param id_book: ID книги
        :return: Словарь с ошибкой либо с успешным удалением
        """

        if get_book_by_id(id_book) is None:
            return abort(409, Key_error=f'book {id_book} not found.'
                                        f'Check the book list and enter the existing book identification number')
        else:
            delete_book_by_id(id_book)
            return {'success': 'book deleted'}, 200

    @swag_from('api_spec/book_id_patch.yml')
    def patch(self, id_book) -> tuple[dict, int]:
        """
        Метод для частичного обновления данных в БД. Сначала находит книгу в БД.
        Затем меняет в ней переданные параметры, делает новый объект класса Book и UPDATE-ит данные в БД
        новым классом
        :param id_book: ID книги
        :return: Словарь с успешным обновлением
        """
        data = request.json
        schema = BookPatchSchema()
        updated_book = schema.load(data)
        book_patch = BookPatch(id=id_book, title=updated_book['title'], author=updated_book['author'])
        update_book_by_id_patch(schema.dump(book_patch))
        return {'success': 'book updated'}, 201


class AuthorEditor(Resource):
    @swag_from_json("api_spec/api_spec_json/get_by_ip.json")
    def get(self, id_author):
        """
        Метод для просмотра всех книг автора
        :param id_author: ID автора
        :return: Список со словарем авторов или ошибку 409
        """
        schema = BookByAuthorSchema()
        data = get_author_by_id(id_author)
        if len(data) == 0:
            return abort(409, Key_error=f'author id={id_author} not found or not have book.')
        return schema.dump(data, many=True), 200

    @swag_from_json("api_spec/api_spec_json/del_by_ip.json")
    def delete(self, id_author) -> tuple[dict, int]:
        """
        Метод удаляющий запись с БД
        :param id_author: ID автора
        :return: Словарь с удачным удалением или ошибку 409
        """
        data = get_author_by_id(id_author)
        if len(data) == 0:
            return abort(409, Key_error=f'author id={id_author} not found or not have book.')
        delete_author_by_id(id_author)
        return {'success': 'book deleted'}, 200



api.add_resource(BookList, '/api/books')
api.add_resource(AuthorList, '/api/authors')
api.add_resource(BookEditor, '/api/books/<int:id_book>')
api.add_resource(AuthorEditor, '/api/authors/<int:id_author>')

if __name__ == '__main__':
    init_db(initial_records=DATA, initial_autor=AUTHOR_NAME)
    app.run(debug=True)
