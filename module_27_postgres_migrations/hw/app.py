import os
import logging
import time
from time import sleep

import requests
from flask import Flask, jsonify
from requests import HTTPError
from sqlalchemy import create_engine, Column, String, Integer, VARCHAR, Boolean, ForeignKey, JSON
from sqlalchemy.dialects.postgresql import ARRAY
from sqlalchemy.orm import sessionmaker, declarative_base

app = Flask(__name__)

DATABASE_URL = os.getenv('DATABASE_URL')
engine = create_engine(DATABASE_URL, echo=False, connect_args={'client_encoding': 'utf8'})
Base = declarative_base()
Session = sessionmaker(bind=engine)
session = Session()

logger = logging.getLogger('app')
logger.setLevel('INFO')
console_handler = logging.StreamHandler()
console_handler.setLevel('INFO')
formatter = logging.Formatter(
    '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
console_handler.setFormatter(formatter)
logger.addHandler(console_handler)


class Coffee(Base):
    __tablename__ = 'coffee'
    id = Column(Integer, primary_key=True, nullable=False)
    title = Column(String(200), nullable=False)
    origin = Column(String(200))
    intensifier = Column(String(100))
    notes = Column(ARRAY(String))

    def __repr__(self):
        return f'<Coffee {self.title}>'

    def to_json(self):
        return {c.name: getattr(self, c.name) for c in self.__table__.columns}


class Users(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, nullable=False)
    name = Column(VARCHAR(50), nullable=False)
    has_sale = Column(Boolean)
    address = Column(JSON)
    coffee_id = Column(Integer, ForeignKey('coffee.id', onupdate='CASCADE'))

    def __repr__(self):
        return f'<User {self.name}>'


def name_creator():
    try:
        response = requests.get('https://random-data-api.com/api/name/random_name?size=10')
        response.raise_for_status()
        name_data = response.json()
        logger.debug(name_data)
        time, sleep(2)
        address = address_creator()
        for num in range(len(name_data)):
            logger.debug(f"Имя: {name_data[num]['first_name']}, Адрес: {address[num]}")
            name = Users(name=name_data[num]['first_name'], address=address[num])
            session.add(name)
            session.commit()
    except requests.exceptions.HTTPError as err:
        logger.error(err)
        return {'Error': err.__str__()}


def address_creator():
    try:
        response = requests.get('https://random-data-api.com/api/address/random_address?size=10')
        response.raise_for_status()
        data = response.json()
        logger.debug(data)
        address_list = []
        for address in data:
            data = {"City": address['city'], "Street": address['street_name']}
            logger.debug(f"Адрес: {data}")
            address_list.append(data)
        return address_list
    except requests.exceptions.HTTPError as err:
        logger.error(err)
        return {'Error': err.__str__()}


def coffee_creator():
    try:
        response = requests.get('https://random-data-api.com/api/coffee/random_coffee?size=10')
        response.raise_for_status()
        coffee_data = response.json()
        logger.debug(coffee_data)
        for coffee_info in coffee_data:
            logger.debug(f"title: {coffee_info['blend_name']}, origin: {coffee_info['origin']},"
                         f"notes: {coffee_info['notes']}, intensifier: {coffee_info['intensifier']}")
            coffee = Coffee(title=coffee_info['blend_name'], origin=coffee_info['origin'],
                            notes=coffee_info['notes'].split(','), intensifier=coffee_info['intensifier'])
            session.add(coffee)
            session.commit()
    except requests.exceptions.HTTPError as err:
        logger.error(err)
        return {'Error': err.__str__()}


@app.route('/create_data')
def create_data():
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)
    session.commit()
    name_creator()
    time.sleep(2)
    coffee_creator()
    return jsonify({'Database created': True})


@app.route('/')
def index():
    with engine.connect() as connection:
        return {"Hello": "World"}


if __name__ == '__main__':
    app.run()
