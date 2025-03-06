import os

from flask import Flask
from sqlalchemy import create_engine

app = Flask(__name__)

DATABASE_URL = os.getenv('DATABASE_URL')

engine = create_engine(DATABASE_URL)

@app.route('/')
def index():
    with engine.connect() as connection:
        return {"Hello": "World"}

if __name__ == '__main__':
    app.run()