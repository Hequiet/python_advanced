from datetime import datetime

from apispec.ext.marshmallow import MarshmallowPlugin
from apispec_webframeworks.flask import FlaskPlugin
from flask_restx import Resource
from flask import Flask, jsonify, request, make_response

from flasgger import Swagger, APISpec, swag_from


from table import Book, Author, Students, ReceivingBooks, api, app, session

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


class BookList(Resource):
    @swag_from('api_spec/get_book.yml')
    def get(self):
        products = session.query(Book).all()
        products_list = []
        for product in products:
            product_as_dict = product.to_json()
            products_list.append(product_as_dict)
        return make_response(jsonify(products_list), 200)

    @swag_from('api_spec/post_book.yml')
    def post(self):
        name = request.form.get('name', type=str)
        count = request.form.get('count', type=int, default=1)
        release_data = request.form.get('release_data', type=str)
        author_id = request.form.get('author_id', type=int)
        new_book = Book(name=name,
                        count=count,
                        release_data=datetime.strptime(release_data, "%d-%m-%Y").date(),
                        author_id=author_id)

        session.add(new_book)
        session.commit()
        return "Success", 201


class ReceivingBooksList(Resource):
    def get(self):
        result = session.query(ReceivingBooks).all()
        day_list = list()

        for row in result:
            try:
                count_days = row.count_date_with_book
                day_list.append({f'book_id = {row.book_id}': f"{count_days[0]} дней"})
            except TypeError as t:
                day_list.append({f'book_id = {row.book_id}': f'Ошибка дней. Необходимо проверить правильность даты.'
                                                             f' Кол-во дней с момента взятия {count_days}'})

        return {'Список книг': day_list}

    def post(self):
        book_id = request.form.get('book_id', type=int)
        student_id = request.form.get('student_id', type=int)
        date_of_issue = request.form.get('date_of_issue', type=str)
        date_to_return = request.form.get('date_to_return', type=str, default=None)
        new_receiving_book = ReceivingBooks(book_id=book_id,
                                            student_id=student_id,
                                            date_of_issue=datetime.strptime(date_of_issue, "%d-%m-%Y").date(),
                                            date_to_return=(datetime.strptime(date_to_return, "%d-%m-%Y").date()
                                                            if date_to_return is not None else None)
                                            )
        session.add(new_receiving_book)
        session.commit()
        return "Success", 201


class ReceivingBooksById(Resource):
    def get(self, id_book):
        try:
            result = session.query(ReceivingBooks).filter(ReceivingBooks.book_id == id_book).one_or_none()
            count_days = result.count_date_with_book
            if count_days[1]:
                return {'Вернули книгу': ('Да' if count_days[1] else 'Нет'), 'Кол-во дней пользования': count_days[0]}
            else:
                return {'Вернули книгу': ('Да' if count_days[1] else 'Нет'),
                        'Дней прошло с момента взятия': count_days[0]}
        except AttributeError as e:
            return {f'Ошибка {type(e).__name__}': 'Возможно такого ID книги не существует'}

    def patch(self, id_book):
        book_id = request.form.get('book_id', type=int)
        student_id = request.form.get('student_id', type=int)
        date_of_issue = request.form.get('date_of_issue', type=str)
        date_to_return = request.form.get('date_to_return', type=str, default=None)

        new_receiving_book = session.query(ReceivingBooks).filter(ReceivingBooks.book_id == id_book).one_or_none()
        print(new_receiving_book)
        if book_id:
            new_receiving_book.book_id = book_id
        if student_id:
            new_receiving_book.student_id = student_id
        if date_of_issue:
            new_receiving_book.date_of_issue = datetime.strptime(date_of_issue, "%d-%m-%Y").date()
        if date_to_return:
            new_receiving_book.date_to_return = datetime.strptime(date_to_return, "%d-%m-%Y").date()
        session.commit()
        return "Success", 201


class StudentsScholarship(Resource):
    def get(self):
        return Students.scholarship_check()


class StudentAvgScore(Resource):
    def get(self, avg_score):
        return Students.avg_check(avg_score)


class Debtor(Resource):
    def get(self):
        result = session.query(ReceivingBooks).all()
        # TODO после добавления "выражения" в модель, попробуйте сразу одним запросом получить должников, без
        #  "фильтрации" на python как ниже в for
        day_list = list()

        for row in result:
            count_days = row.count_date_with_book
            if count_days[0] > 14:
                day_list.append({f'Student ID = {row.student_id}':
                                     f"Держит книгу c ID {row.book_id} - {count_days[0]} дней"})
        return day_list


class GiveBook(Resource):
    def post(self):
        book_id = request.form.get('book_id', type=int)
        student_id = request.form.get('student_id', type=int)
        new_receiving_book = ReceivingBooks(book_id=book_id,
                                            student_id=student_id,
                                            date_of_issue=datetime.now().date())
        session.add(new_receiving_book)
        session.commit()
        return {'Success': True}, 201


class TakeBook(Resource):
    def post(self):
        book_id = request.form.get('book_id', type=int)
        student_id = request.form.get('student_id', type=int)
        try:
            data = session.query(ReceivingBooks).filter(ReceivingBooks.book_id == book_id,
                                                        ReceivingBooks.student_id == student_id,
                                                        ReceivingBooks.date_to_return == None).one_or_none()
            if data is None:
                raise ValueError
            else:
                data.date_to_return = datetime.now().date()
                session.commit()
                return {'Success': True}, 200
        except ValueError:
            return {'Ошибка': 'Пары book_id и student_id не найдены'}, 400


class FindBook(Resource):
    def post(self):
        find_string = request.form.get('find_string', type=str)
        books = session.query(Book).filter(Book.name.like(f'%{find_string}%')).all()
        result = list()
        for book in books:
            result.append(book.to_json())
        return make_response(jsonify(result), 200)

api.add_resource(BookList, '/books')
api.add_resource(ReceivingBooksList, '/receiving_books')
api.add_resource(ReceivingBooksById, '/receiving_book_by_id/<int:id_book>')
api.add_resource(StudentsScholarship, '/students/scholarship')
api.add_resource(StudentAvgScore, '/students/avg_score/<float:avg_score>')
api.add_resource(Debtor, '/students/debtor')
api.add_resource(GiveBook, '/give_book')
api.add_resource(TakeBook, '/take_book')
api.add_resource(FindBook, '/find_book')

if __name__ == '__main__':
    app.run(debug=True)
