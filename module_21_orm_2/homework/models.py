from datetime import datetime
from typing import Dict, Any, Union

import sqlalchemy
from flask import Flask
from flask_restx import Api
from sqlalchemy import Column, Integer, String, Date, Float, Boolean, create_engine, ForeignKey, Table, func
from sqlalchemy.ext.hybrid import hybrid_property
from sqlalchemy.orm import declarative_base, sessionmaker, relationship, backref

app = Flask(__name__)
api = Api(app)
engine = create_engine('sqlite:///library.db', echo=False)
Base = declarative_base()
Session = sessionmaker(bind=engine)
session = Session()

integration_table = Table('integration_table',
                          Base.metadata,
                          Column('student_id', Integer, ForeignKey('students.id')),
                          Column('book_id', Integer, ForeignKey('receiving_books.book_id')))


class Book(Base):
    __tablename__ = 'books'
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    count = Column(Integer, default=1)
    release_data = Column(Date, nullable=False)
    author_id = Column(Integer, ForeignKey('authors.id'), nullable=False)
    author = relationship('Author', backref=backref("books",
                                                    cascade="all, delete-orphan", lazy="select"))
    students = relationship('ReceivingBooks', back_populates='book')

    def __repr__(self):
        return f"Книга {self.name}, в кол-ве {self.count}, дата выпуска {self.release_data}, автор {self.author}"

    def to_json(self) -> Dict[str, Any]:
        book_dict = {
            "id": self.id,
            "name": self.name,
            "count": self.count,
            "release_data": self.release_data.strftime("%d-%m-%Y"),
            "author": self.author.name + ' ' + self.author.surname,

        }
        return book_dict


class Author(Base):
    __tablename__ = 'authors'
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    surname = Column(String, nullable=False)

    def __repr__(self):
        return f"Автор {self.name} {self.surname}"


class Students(Base):
    __tablename__ = 'students'
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    surname = Column(String, nullable=False)
    phone = Column(String, nullable=False)
    email = Column(String, nullable=False)
    average_score = Column(Float, nullable=False)
    scholarship = Column(Boolean, nullable=False)

    books = relationship('ReceivingBooks',
                         secondary=integration_table,
                         back_populates='student')

    @classmethod
    def scholarship_check(cls):
        students = session.query(cls).filter(cls.scholarship == True).all()
        result = list()
        for student in students:
            result.append({f"{student.name} {student.surname}": 'Стипендия начисляется'})
        return result

    @classmethod
    def avg_check(cls, avg_score):
        students = session.query(cls).filter(cls.average_score > avg_score).all()
        result = list()
        for student in students:
            result.append({f"{student.name} {student.surname}": f"Средний балл {student.average_score}"})
        return {f"Студенты у которых средний балл выше {avg_score}": result}

    def __getitem__(self, item: str) -> Union[int, str]:
        return getattr(self, item)

    def __repr__(self):
        return (f"Студент {self.name} {self.surname}. Телефон {self.phone}, email {self.email}. "
                f"Средний балл {self.average_score}. Наличие стипендии {self.scholarship}")


class ReceivingBooks(Base):
    __tablename__ = 'receiving_books'
    id = Column(Integer, primary_key=True)
    book_id = Column(Integer, ForeignKey('books.id'), nullable=False)
    student_id = Column(Integer, ForeignKey('students.id'), nullable=False)
    date_of_issue = Column(Date, nullable=False)
    date_to_return = Column(Date)

    book = relationship("Book", back_populates="students")
    student = relationship("Students",
                           secondary=integration_table,
                           back_populates="books")

    @hybrid_property
    def count_date_with_book(self):
        try:
            if self.date_to_return is not None:
                result = self.date_to_return - self.date_of_issue
                if int(result.days) < 0:
                    raise ValueError
                return result.days, True
            else:
                result = datetime.now().date() - self.date_of_issue
                if int(result.days) < 0:
                    raise ValueError
                return result.days, False
        except ValueError as e:
            return result.days, False

    @count_date_with_book.expression
    def count_date_with_book(cls):
        """Количество дней, которое читатель держит/держал книгу у себя"""
        end_date = sqlalchemy.case(
            (cls.date_to_return != None, cls.date_to_return),
            else_=sqlalchemy.func.now())
        return sqlalchemy.func.julianday(end_date) - sqlalchemy.func.julianday(cls.date_of_issue)

    def __repr__(self):
        return (f"ID книги {self.book_id}, ID студента {self.student_id},"
                f"Дата взятия книги {self.date_of_issue}, Дата сдачи {self.date_to_return}")


@app.before_request
def before_request_func():
    Base.metadata.create_all(engine)
