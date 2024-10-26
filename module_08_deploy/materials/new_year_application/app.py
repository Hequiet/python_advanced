import os

from flask import Flask, render_template, send_from_directory

root_dir = os.path.dirname(os.path.abspath(__file__))

static_folder = os.path.join(root_dir, "templates/static")

app = Flask(__name__, static_folder=static_folder)


@app.route("/")
def index():
    return render_template("index.html")


@app.route('/static/<path:path>')
def send_static(path):
    return send_from_directory('static', path)


if __name__ == "__main__":
    app.run()
