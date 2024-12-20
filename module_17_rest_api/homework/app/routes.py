from flask import Flask, request
from flask_restful import Api, Resource
from marshmallow import ValidationError

from models import (
    DATA,
    AUTHOR_NAME,
    get_all_books,
    get_all_authors,
    init_db,
    add_book,
    add_author
)
from schemas import BookSchema, AuthorSchema

app = Flask(__name__)
api = Api(app)


class BookList(Resource):
    def get(self) -> tuple[list[dict], int]:
        schema = BookSchema()
        return schema.dump(get_all_books(), many=True), 200

    def post(self) -> tuple[dict, int]:
        data = request.json
        schema = BookSchema()
        try:
            book = schema.load(data)
        except ValidationError as exc:
            return exc.messages, 400

        book = add_book(book)
        return schema.dump(book), 201

class AuthorList(Resource):
    def get(self) -> tuple[list[dict], int]:
        schema = AuthorSchema()
        return schema.dump(get_all_authors(), many=True), 200

    def post(self) -> tuple[dict, int]:
        data = request.json
        schema = AuthorSchema()
        try:
            author = schema.load(data)
        except ValidationError as exc:
            return exc.messages, 400
        author = add_author(author)
        return schema.dump(author), 201

class BookEditor(Resource):
    def put(self) -> tuple[dict, int]:
        data = request.json
        print(data)


api.add_resource(BookList, '/api/books')
api.add_resource(AuthorList, '/api/authors')
api.add_resource(BookEditor, '/api/books/<int:id>')

if __name__ == '__main__':
    init_db(initial_records=DATA, initial_autor=AUTHOR_NAME)
    app.run(debug=True)
