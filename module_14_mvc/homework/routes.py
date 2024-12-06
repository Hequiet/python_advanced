import flask
from flask import Flask, render_template, request, url_for, redirect
from typing import List
from flask_wtf import FlaskForm
from wtforms import StringField
from wtforms.validators import InputRequired


from models import init_db, get_all_books, DATA, add_book, search, search_count

class RegistrationForm(FlaskForm):
    author = StringField(validators=[InputRequired()])
    title = StringField(validators=[InputRequired()])

class RegistrationForms(FlaskForm):
    author = StringField(validators=[InputRequired()])


app: Flask = Flask(__name__)


def _get_html_table_for_books(books: List[dict]) -> str:
    table = """
<table>
    <thead>
    <tr>
        <th>ID</td>
        <th>Title</td>
        <th>Author</td>
    </tr>
    </thead>
    <tbody>
        {books_rows}
    </tbody>
</table>
"""
    rows: str = ''
    for book in books:
        rows += '<tr><td>{id}</tb><td>{title}</tb><td>{author}</tb></tr>'.format(
            id=book['id'], title=book['title'], author=book['author'],
        )
    return table.format(books_rows=rows)


@app.route('/books')
def all_books() -> str:
    return render_template(
        'index.html',
        books=get_all_books(),
    )


@app.route('/books/form', methods=['GET', 'POST'])
def get_books_form() -> str:
    form = RegistrationForm()
    if request.method == 'POST':
        if form.validate_on_submit():
            title, author = form.title.data, form.author.data
            add_book(title=title, author=author)
        return redirect(url_for('all_books'), 301)
    else:
        return render_template('add_book.html')


@app.route('/books/search', methods=['GET', 'POST'])
def author_search():
    form = RegistrationForms()
    if request.method == 'POST':
        if form.validate_on_submit():
            author = form.author.data
            return render_template(
            'index.html',
            books=search(author),
            )
    else:
        return render_template('search_author.html')

@app.route('/books/<int:id_book>')
def count_search_books(id_book):
    # TODO это должно быть представление детального представления книги по её id
    search_count()
    return f"Privet {id_book}"

if __name__ == '__main__':
    init_db(DATA)
    app.config["WTF_CSRF_ENABLED"] = False
    app.run(debug=True)
