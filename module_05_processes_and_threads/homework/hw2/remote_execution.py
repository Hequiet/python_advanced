"""
Напишите эндпоинт, который принимает на вход код на Python (строка)
и тайм-аут в секундах (положительное число не больше 30).
Пользователю возвращается результат работы программы, а если время, отведённое на выполнение кода, истекло,
то процесс завершается, после чего отправляется сообщение о том, что исполнение кода не уложилось в данное время.
"""
import re
import shlex
import subprocess

from flask import Flask
from flask_wtf import FlaskForm
from wtforms import StringField, IntegerField
from wtforms.validators import InputRequired, NumberRange

app = Flask(__name__)

def validate_shell_true(text):
    if re.search(r'^(\s*shell\s*=\s*)', text):
        raise ValueError('Введена небезопасная команда shell = True')


class CodeForm(FlaskForm):
    code = StringField(validators=[InputRequired()])
    timeout = IntegerField(validators=[InputRequired(), NumberRange(min=0, max=30)])


def run_python_code_in_subprocess(code: str, timeout: int):
    x = f'prlimit --nproc=1:1 python -c {shlex.quote(code)}'
    y = shlex.split(x)
    res = subprocess.Popen(y, stdout=subprocess.PIPE,
                           stderr=subprocess.PIPE,
                           stdin=subprocess.PIPE
                           )
    try:
        outs, errs = res.communicate(timeout=timeout)
    except subprocess.TimeoutExpired:
        res.kill()
        return 'Код не успел выполниться', 400
    return errs.decode(), outs.decode()


@app.route('/run_code', methods=['POST'])
def run_code():
    form = CodeForm()
    if form.validate_on_submit():
        code, timeout = form.code.data, form.timeout.data
        try:
            validate_shell_true(code)
        except ValueError as e:
            return f'Небезопасный ввод: {e}', 400
        result = run_python_code_in_subprocess(code, timeout)
        if isinstance(result, tuple):
            if result[0]:
                return f'Ошибка кода: {result[0]}', 400
            else:
                return f'Результат кода: {result[1]}'
        elif isinstance(result, str):
            return result
    return f"Неверный ввод, {form.errors}", 400


if __name__ == '__main__':
    app.config["WTF_CSRF_ENABLED"] = False
    app.run(debug=True)
