import json
from http.cookiejar import debug

from flask import Flask, request


app = Flask(__name__)
messages_list = list()

@app.route('/log', methods=['POST'])
def log():
    """
    Записываем полученные логи которые пришли к нам на сервер
    return: текстовое сообщение об успешной записи, статус код успешной работы

    """
    form = request.form
    messages_list.append(f'{form['levelname']} | {form["name"]} | {form['asctime']} | {form["lineno"]} | {form["msg"]}')
    return 'ok', 200

@app.route('/logs', methods=['GET'])
def logs():
    """
    Рендерим список полученных логов
    return: список логов обернутый в тег HTML <pre></pre>
    """
    return f'<pre>{'\n'.join(messages_list)}</pre>'

if __name__ == '__main__':
    app.config['WTF_CSRF_ENABLED'] = False
    app.run(debug=True)
# TODO запустить сервер