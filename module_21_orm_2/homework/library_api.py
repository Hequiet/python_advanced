import re
from datetime import datetime, date
from functools import wraps
import csv

import sqlalchemy
from apispec.ext.marshmallow import MarshmallowPlugin
from apispec_webframeworks.flask import FlaskPlugin
from flask_restx import Resource
from flask import Flask, jsonify, request, make_response

from flasgger import Swagger, APISpec, swag_from
from sqlalchemy import Float, select, values, event
from sqlalchemy.sql.functions import concat

from models import Book, Author, Students, ReceivingBooks, api, app, session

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


def convert_value(key, value):
    """
    Функция для конвертирования данных в нужные типы данных
    :param key: ключ словаря
    :param value: значение словаря
    :return: конвертированный тип значения словаря
    """
    if key == 'average_score':
        return float(value)
    elif key == 'scholarship':
        if value.lower() == 'true' or value == '1':
            return True
        elif value.lower() == 'false' or value == '0':
            return False
        else:
            raise ValueError(f"Invalid boolean value for 'scholarship': {value}")
    else:
        return value

def validate_data():
    """
    Декоратор проверки наличия автора и книги в БД
    """
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            name = request.form.get('name', type=str)
            author_id = request.form.get('author_id', type=int)
            book_find = session.query(Book).filter(Book.name == name).one_or_none()
            if book_find is not None:
                author_find = session.query(Author).filter(Author.id == author_id).one_or_none()
                if author_find is None:
                    return {'Ошибка': f'Автора с ID {author_id} нет в БД'}, 409
                else:
                    count = request.form.get('count', type=int)
                    book_find.count += count
                    session.commit()
                    return {'Success': 'Книга уже есть в БД. Количество обновлено'}, 201
            return func(*args, **kwargs)

        return wrapper

    return decorator


def validate_phone_number(phone_number):
    """
    Функция валидации номера телефона через регулярные выражения
    :param phone_number: номер телефона
    """
    pattern = re.compile(r'^\+7\(\d{3}\)-\d{3}-\d{2}-\d{2}$')
    if not pattern.match(phone_number):
        raise ValueError(f'Invalid phone number: {phone_number}')


@event.listens_for(Students, 'before_insert')
def receive_before_insert(mapper, connection, target):
    validate_phone_number(target.phone)


class BookList(Resource):
    @swag_from('api_spec/get_book.yml')
    def get(self):
        """
        Метод для получения всех книг
        """
        products = session.query(Book).all()
        products_list = []
        for product in products:
            product_as_dict = product.to_json()
            products_list.append(product_as_dict)
        return make_response(jsonify(products_list), 200)
    # TODO используйте схемы (например from flasgger import Schema), тогда весь этот метод мог бы состоять
    #  из одной строки вроде такой:
    #  return jsonify(schemas.BookResponseSchema().dump(
    #         models.session.query(models.Book).all(),
    #         many=True
    #     ))

    @validate_data()
    @swag_from('api_spec/post_book.yml')
    def post(self):
        """
        Метод для добавления книги в БД
        """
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
        return {"Success": "Книга создана"}, 201


class ReceivingBooksList(Resource):
    def get(self):
        """
        Метод для получения всех взятых книг
        """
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
        """
        Создает новую запись о выдаче книги студенту
        """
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
        student_search = session.query(Students).filter(Students.id == student_id).one_or_none()
        book_search = session.query(Book).filter(Book.id == book_id).one_or_none()
        book_search.count = book_search.count - 1
        student_search.books.append(new_receiving_book)
        session.add(new_receiving_book)
        session.commit()
        return "Success", 201


class AuthorList(Resource):
    def post(self):
        """
        Метод добавления автора
        """
        name = request.form.get('name', type=str)
        surname = request.form.get('surname', type=str)

        new_author = Author(name=name, surname=surname)
        session.add(new_author)
        session.commit()
        return "Success", 201


class ReceivingBooksById(Resource):
    def patch(self, id_book, id_student):
        """
        Метод по исправлению записи в выданных книг в БД
        :param id_book: ID книги
        :param id_student: ID студента
        """
        book_id = request.form.get('book_id', type=int)
        student_id = request.form.get('student_id', type=int)
        date_of_issue = request.form.get('date_of_issue', type=str)
        date_to_return = request.form.get('date_to_return', type=str, default=None)

        new_receiving_book = session.query(ReceivingBooks).filter(ReceivingBooks.book_id == id_book,
                                                                  ReceivingBooks.student_id == id_student).one_or_none()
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
        """
        Метод для выведения студентов получающих стипендию
        """
        return Students.scholarship_check()


class StudentAvgScore(Resource):
    def get(self, avg_score):
        """
        Метод для выведения студентов со средним баллом выше указанного
        :param avg_score:  средний балл
        """
        return Students.avg_check(avg_score)


class Debtor(Resource):
    def get(self):
        """
        Метод для получения должников
        """
        results = session.query(ReceivingBooks).filter(ReceivingBooks.count_date_with_book > 14).all()
        day_list = list()
        for result in results:
            day_list.append({f'Student ID = {result.student_id}':
                                 f"Держит книгу c ID {result.book_id} - {result.count_date_with_book[0]} дней"})
        return day_list


class GiveBook(Resource):
    def post(self):
        """
        Метод для выдачи книги
        """
        book_id = request.form.get('book_id', type=int)
        student_id = request.form.get('student_id', type=int)
        find_student_in_receiving = session.query(ReceivingBooks).filter(ReceivingBooks.student_id == student_id,
                                                                         ReceivingBooks.book_id == book_id).one_or_none()
        find_student = session.query(Students).filter(Students.id == student_id).one_or_none()
        if find_student is None:
            return {'Ошибка': f'Студента с ID {student_id} нет в БД'}, 409
        elif session.query(Book).filter(Book.id == book_id).one_or_none() is None:
            return {'Ошибка': f'Книги с ID {book_id} нет в БД'}, 409
        elif find_student_in_receiving is None:
            new_receiving_book = ReceivingBooks(book_id=book_id,
                                                student_id=student_id,
                                                date_of_issue=datetime.now().date())
            book_search = session.query(Book).filter(Book.id == book_id).one_or_none()
            book_search.count = book_search.count - 1
            session.add(new_receiving_book)
            session.commit()
            return {'Success': f'Студенту {student_id} выдана книга с ID {book_id}'}, 201
        else:
            return {'Ошибка': f'Студенту {student_id} уже выдана книга с ID {book_id}'}, 400


class TakeBook(Resource):
    def post(self):
        """
        Метод для забора книги
        """
        book_id = request.form.get('book_id', type=int)
        student_id = request.form.get('student_id', type=int)
        find_student = session.query(Students).filter(Students.id == student_id).one_or_none()
        if find_student is None:
            return {'Ошибка': f'Студента с ID {student_id} нет в БД'}, 409
        elif session.query(Book).filter(Book.id == book_id).one_or_none() is None:
            return {'Ошибка': f'Книги с ID {book_id} нет в БД'}, 409
        data = session.query(ReceivingBooks).filter(ReceivingBooks.book_id == book_id,
                                                    ReceivingBooks.student_id == student_id,
                                                    ReceivingBooks.date_to_return == None).one_or_none()
        data.date_to_return = datetime.now().date()
        book_search = session.query(Book).filter(Book.id == book_id).one_or_none()
        book_search.count = book_search.count + 1
        session.commit()
        return {'Success': True}, 200


class FindBook(Resource):
    def post(self):
        """
        Метод для поиска книги в БД
        """
        find_string = request.form.get('find_string', type=str)
        books = session.query(Book).filter(Book.name.like(f'%{find_string}%')).all()
        result = list()
        for book in books:
            result.append(book.to_json())
        return make_response(jsonify(result), 200)


class FindBookByIdAuthor(Resource):
    def get(self, id_author):
        """
        Метод поиска книги по автору
        :param id_author: ID автора
        """
        books = session.query(Book.count, Book.name).filter(Book.author_id == id_author).all()
        books_list = list()
        for book in books:
            books_list.append({book.name: book.count})
        return make_response(jsonify(books_list), 200)


class ReadingBook(Resource):
    def get(self, id_student):
        """
        Метод предлагающий книги студенту, авторов которых он прочитал
        :param id_student: ID студента
        """
        if session.query(Students).filter(Students.id == id_student).one_or_none() is not None:
            student_book = (session.query(Book.author_id, Book.name)
                            .join(ReceivingBooks, ReceivingBooks.book_id == Book.id)
                            .filter(ReceivingBooks.student_id == id_student).all())
            student_book_list = list()
            for book in student_book:
                authors = (session.query(Book)
                           .outerjoin(Author, Book.author_id == Author.id)
                           .outerjoin(ReceivingBooks, ReceivingBooks.book_id == Book.id)
                           .filter(Book.author_id == book[0], Book.name != book[1])).all()
                if len(authors) != 0:
                    list_book = list()
                    for author in authors:
                        list_book.append(author.name)
                    student_book_list.append({
                        f'Студент {id_student} прочитал книгу {book.name}, ещё книги'
                        f' от автора с ID {book.author_id}': list_book})
                else:
                    return {'Success': 'Студент прочитал все книги авторов которых он брал'}, 200
            return make_response(jsonify(student_book_list), 200)
        else:
            return {'Error': f'Студента с ID {id_student} нет в БД'}, 409


class AvgBookInMonth(Resource):
    def get(self):
        """
        Метод считающий среднее кол-во взятых книг в месяц
        """
        data_start = (2024, 2, 1)
        data_end = (2024, 2, 28)
        count_books_and_stud = (session.query(sqlalchemy.func.count(ReceivingBooks.book_id).label('count_books'),
                                              sqlalchemy.func.count(ReceivingBooks.student_id.distinct()).label(
                                                  'count_stud'))
        .filter(
            ReceivingBooks.date_of_issue.between(date(data_start[0], data_start[1], data_start[2]),
                                                 date(data_end[0], data_end[1], data_end[2])))).subquery()
        result = session.query(sqlalchemy.func.cast(count_books_and_stud.c.count_books, Float) / sqlalchemy.func.cast(
            count_books_and_stud.c.count_stud, Float))

        print(result.scalar())
        return {
            f'Среднее число взятых книг за период в {date(data_start[0], data_start[1], data_start[2])}'
            f' по {date(data_end[0], data_end[1], data_end[2])}': result.scalar()}


class TopBookByStudentAvgScore(Resource):
    def get(self):
        """
        Метод выводящий часто заказываемые книги у студентов со ср. баллом 4+
        """
        result = (session.query(ReceivingBooks.book_id, sqlalchemy.func.count(ReceivingBooks.student_id))
                  .join(Students, Students.id == ReceivingBooks.student_id)
                  .where(Students.average_score > 4).group_by(ReceivingBooks.book_id)
                  .order_by(sqlalchemy.func.count(ReceivingBooks.student_id).desc()))
        name_book = session.query(Book.name).filter(Book.id == result.first()[0]).scalar()
        return make_response(jsonify({'Часто заказываемая книга у студентов со средним балом выше 4': name_book}), 200)


class Top10Reader(Resource):
    def get(self):
        """
        Метод выводящий топ 10 студентов по прочитанным книгам
        """
        result = (session.query(concat('Студент ', Students.name, ' ', Students.surname),
                                concat('Прочитано книг - ', sqlalchemy.func.count(ReceivingBooks.student_id)))
                  .join(Students, Students.id == ReceivingBooks.student_id)
                  .group_by(ReceivingBooks.student_id)
                  .order_by(sqlalchemy.func.count(ReceivingBooks.student_id).desc())
                  .limit(10))
        b = dict(result.all())
        return make_response(jsonify(b), 200)


class CsvReader(Resource):
    def patch(self):
        """
        Метод читающий CSV файли и добавляющий студентов в БД
        """
        route_csv = request.form.get('route_csv', type=str)
        student_data = list()
        with open(route_csv, newline='') as file:
            reader = csv.DictReader(file, delimiter=';')
            for row in reader:
                converted_dict = {key : convert_value(key, value) for key, value in row.items()}
                student_data.append(converted_dict)

        session.bulk_insert_mappings(Students, student_data)
        session.commit()
        session.close()

class AddStudent(Resource):

    def post(self):
        """
        Метод для добавления студента в БД с валидацией номера телефона
        """
        name = request.form.get('name', type=str)
        surname = request.form.get('surname', type=str)
        phone = request.form.get('phone', type=str)
        email = request.form.get('email', type=str)
        average_score = request.form.get('average_score', type=float)
        scholarship = request.form.get('scholarship', type=bool)
        try:
            new_student = Students(name=name,
                                   surname=surname,
                                   phone=phone,
                                   email=email,
                                   average_score=average_score,
                                   scholarship=scholarship)
            session.add(new_student)
            session.commit()
        except ValueError as err:
            session.rollback()
            return make_response(jsonify({'Error': f'{str(err)}. Необходимый формат +7(9**)-***-**-**'}), 400)

api.add_resource(BookList, '/books')
api.add_resource(ReceivingBooksList, '/receiving_books')
api.add_resource(ReceivingBooksById, '/receiving_book_by_id/<int:id_book>/<int:id_student>')
api.add_resource(StudentsScholarship, '/students/scholarship')
api.add_resource(StudentAvgScore, '/students/avg_score/<float:avg_score>')
api.add_resource(Debtor, '/students/debtor')
api.add_resource(GiveBook, '/give_book')
api.add_resource(TakeBook, '/take_book')
api.add_resource(FindBook, '/find_book')
api.add_resource(AuthorList, '/author')
api.add_resource(FindBookByIdAuthor, '/find_book_by_id_author/<int:id_author>')
api.add_resource(ReadingBook, '/reading_book/<int:id_student>')
api.add_resource(AvgBookInMonth, '/avg_book_in_month')
api.add_resource(TopBookByStudentAvgScore, '/top_book_by_student_avg_score')
api.add_resource(Top10Reader, '/top_10')
api.add_resource(CsvReader, '/csv')
api.add_resource(AddStudent, '/add_student')

if __name__ == '__main__':
    app.run(debug=True)
