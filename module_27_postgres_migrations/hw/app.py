import os
import logging
import random
import time

import requests
from flask import Flask, jsonify, request
from sqlalchemy import create_engine, Column, String, Integer, VARCHAR, Boolean, ForeignKey, JSON, func, select
from sqlalchemy.dialects.postgresql import ARRAY
from sqlalchemy.orm import sessionmaker, declarative_base

app = Flask(__name__)

DATABASE_URL = os.getenv('DATABASE_URL', 'postgresql+psycopg2://admin:admin@db:5432/mydatabase')
# DATABASE_URL ='postgresql+psycopg2://admin:admin@db:5432/mydatabase'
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
    surname = Column(VARCHAR(50))
    patronomic = Column(VARCHAR(50))
    has_sale = Column(Boolean)
    address = Column(JSON)
    coffee_id = Column(Integer, ForeignKey('coffee.id', onupdate='CASCADE'))

    def __repr__(self):
        return f'<User {self.name}>'

    def to_json(self):
        return {c.name: getattr(self, c.name) for c in self.__table__.columns}


def name_creator(coffee_id):
    try:
        response = requests.get('https://random-data-api.com/api/name/random_name?size=10')
        response.raise_for_status()
        name_data = response.json()
        # logger.debug(name_data)
        time.sleep(2)
        address = address_creator()
        for num in range(len(name_data)):
            rand_coffee_id = random.choice(coffee_id)
            logger.debug(f"Имя: {name_data[num]['first_name']}, "
                         f"Адрес: {address[num]}, "
                         f"ID кофе: {rand_coffee_id}")
            name = Users(name=name_data[num]['first_name'],
                         address=address[num],
                         coffee_id=rand_coffee_id)
            session.add(name)
        logger.info("Люди созданы")
        session.commit()
    except requests.exceptions.HTTPError as err:
        logger.error(f"error: {err.__str__()}")
        logger.error(err)
        return {'Error': err.__str__()}


def address_creator():
    try:
        response = requests.get('https://random-data-api.com/api/address/random_address?size=10')
        response.raise_for_status()
        data = response.json()
        # logger.debug(data)
        address_list = []
        for address in data:
            data = {"City": address['city'], "Street": address['street_name']}
            logger.debug(f"Адрес: {data}")
            address_list.append(data)
        logger.info('Адреса созданы')
        return address_list
    except requests.exceptions.HTTPError as err:
        logger.error(f"error: {err.__str__()}")
        logger.error(err)
        return {'Error': err.__str__()}


def coffee_creator():
    try:
        response = requests.get('https://random-data-api.com/api/coffee/random_coffee?size=10')
        response.raise_for_status()
        coffee_data = response.json()
        # logger.debug(coffee_data)
        for coffee_info in coffee_data:
            logger.debug(f"title: {coffee_info['blend_name']}, origin: {coffee_info['origin']},"
                         f"notes: {coffee_info['notes']}, intensifier: {coffee_info['intensifier']}")
            coffee = Coffee(title=coffee_info['blend_name'], origin=coffee_info['origin'],
                            notes=coffee_info['notes'].split(','), intensifier=coffee_info['intensifier'])
            session.add(coffee)
        session.commit()
        logger.info("Кофе созданы")
        logger.debug([coffee.id for coffee in session.query(Coffee.id).all()])
        return [coffee.id for coffee in session.query(Coffee.id).all()]
    except requests.exceptions.HTTPError as err:
        logger.error(f"error: {err.__str__()}")
        logger.error(err)
        return {'Error': err.__str__()}


def get_user(new_user):
    user_info = (session.query(Users.id, Users.name, Users.address, Users.has_sale, Coffee.title)
                 .join(Coffee, Users.coffee_id == Coffee.id).where(Users.id == new_user.id))
    results = user_info.all()
    dict_results = [{"user_id": row.id,
                     "name": row.name,
                     "address": row.address,
                     "has_sale": row.has_sale,
                     "coffee_title": row.title}
                    for row in results]
    return dict_results


@app.route('/create_data', methods=['GET'])
def create_data():
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)
    session.commit()
    coffee_id = coffee_creator()
    time.sleep(2)
    name_creator(coffee_id)
    logger.info("База создана")
    return jsonify({'Database created': True})


@app.route('/', methods=['GET'])
def index():
    with engine.connect() as connection:
        return {"Hello": "World"}


@app.route('/add_user', methods=['POST'])
def create_user():
    data = request.get_json()
    logger.debug(data)
    new_user = Users(name=data['name'],
                     has_sale=data['has_sale'],
                     address=data['address'],
                     coffee_id=data['coffee_id'])
    session.add(new_user)
    session.commit()
    user_info = get_user(new_user)
    logger.info('Пользователь создан')
    return jsonify(user_info), 201


@app.route('/search_coffee', methods=['GET'])
def search_coffee():
    search_term = request.args.get('coffee', '').strip()
    logger.debug(search_term)
    query = (
        session.query(Coffee)
        .filter(
            func.to_tsvector('english', Coffee.title).op('@@')(
                func.plainto_tsquery('english', search_term)
            )
        )
        .all()
    )
    logger.debug(query)
    results = [
        {"id": coffee.id,
         "title": coffee.title,
         "origin": coffee.origin,
         "intensifier": coffee.intensifier,
         "notes": coffee.notes
         }
        for coffee in query
    ]
    logger.info("Кофе найдены")
    return jsonify(results)


@app.route('/uniq', methods=['GET'])
def uniq_notes():
    subquery = select(func.unnest(Coffee.notes).label('notes')).subquery()
    logger.debug(subquery)
    unique_notes = (select(subquery.c.notes)
                    .group_by(subquery.c.notes)
                    .having(func.count(subquery.c.notes) == 1))
    logger.debug(unique_notes)
    result = session.execute(unique_notes).all()
    logger.debug(result)
    result_formated = [coffee[0] for coffee in result]
    logger.debug(result_formated)
    logger.info("Уникальные записи найдены")
    return jsonify({"Уникальные записи": result_formated})


@app.route('/search_address', methods=['GET'])
def search_user_from_address():
    search_term = request.args.get('address', '').strip()
    logger.debug(search_term)
    query = (
        session.query(Users)
        .filter(
            func.to_tsvector('english', Users.address).op('@@')(
                func.plainto_tsquery('english', search_term)
            )
        )
        .all()
    )
    logger.debug(query)
    results = [{"name": user.name, "address": user.address} for user in query]
    logger.info('Люди по адресу найдены')
    return jsonify(results)


if __name__ == '__main__':
    app.run()
