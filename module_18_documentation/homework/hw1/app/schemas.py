from marshmallow import validates, post_load
from flasgger import Schema, fields, ValidationError
from models import get_book_by_title, Book, AuthorName, BookByAuthor, BookPatch


class BookSchema(Schema):
    id = fields.Int(dump_only=True)
    title = fields.Str(required=True)
    author = fields.Int(required=True)

    @validates('title')
    def validate_title(self, title: str) -> None:
        if get_book_by_title(title) is not None:
            raise ValidationError(
                'Book with title "{title}" already exists, '
                'please use a different title.'.format(title=title)
            )

    @post_load
    def create_book(self, data: dict, **kwargs) -> Book:
        return Book(**data)


class AuthorSchema(Schema):
    author_id = fields.Int(dump_only=True)
    first_name = fields.Str(required=True)
    last_name = fields.Str(required=True)
    middle_name = fields.Str()

    @post_load
    def create_author(self, data: dict, **kwargs) -> AuthorName:
        return AuthorName(**data)


class BookByAuthorSchema(Schema):
    id_book = fields.Int(dump_only=True)
    id_author = fields.Int(dump_only=True)
    title = fields.Str(required=True)
    first_name = fields.Str(required=True)
    last_name = fields.Str(required=True)
    middle_name = fields.Str()

    @post_load
    def create_book(self, data: dict, **kwargs) -> BookByAuthor:
        return BookByAuthor(**data)


class BookPatchSchema(Schema):
    id = fields.Int(dump_only=True)
    title = fields.Str()
    author = fields.Int()

    @post_load
    def create_book(self, data: dict, **kwargs) -> Book:
        return BookPatch(**data)