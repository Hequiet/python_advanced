import datetime
from crypt import methods

from flask import Blueprint, jsonify, request
from marshmallow import ValidationError

from . import db, session
from .models import Client, Parking, ClientParking
from .schemas import ClientSchema, ParkingSchema, ParkingInSchema, ParkingOutSchema

main_bp = Blueprint('main_bp', __name__)


@main_bp.before_request
def before_request():
    """
    Проверка состояния парковок перед каждым запросом
    """
    parkings = Parking.query.all()
    for parking in parkings:
        parking.update_opened_status()
    db.session.commit()


@main_bp.route('/')
def index():
    return jsonify('Hello World!')


@main_bp.route('/clients', methods=['GET'])
def clients():
    clients_list = []
    clients = db.session.query(Client).all()
    for person in clients:
        clients_list.append(person.to_dict())

    return jsonify(clients_list)


@main_bp.route('/clients/<int:id>', methods=['GET'])
def client_details(id: int):
    client = db.session.query(Client).filter_by(id=id).one_or_none()
    if client is None:
        return jsonify({'message': 'Client not found'}), 404
    return jsonify(client.to_dict())


@main_bp.route('/clients', methods=['POST'])
def create_client():
    client_data = request.get_json()
    schema = ClientSchema()
    try:
        data = schema.load(client_data)
    except ValidationError as err:
        return jsonify(err.messages), 400
    try:
        db.session.add(data)
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        return jsonify({'message': str(e)}), 500

    return jsonify({"message": 'Client created'}), 201


@main_bp.route('/parkings', methods=['POST'])
def create_parking():
    parking_data = request.get_json()
    schema = ParkingSchema()
    try:
        data = schema.load(parking_data)
    except ValidationError as err:
        return jsonify(err.messages), 400
    new_parking = Parking(
        address=data.address,
        opened=data.opened,
        count_places=data.count_places,
        count_available_places=data.count_places
    )
    try:
        db.session.add(new_parking)
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        return jsonify({'message': str(e)}), 500

    return jsonify({"message": "Parking created successfully"}), 201


@main_bp.route('/client_parking', methods=['POST', 'DELETE'])
def update_parking():
    if request.method == 'POST':
        parking_data = request.get_json()
        schema = ParkingInSchema()
        try:
            data = schema.load(parking_data)
        except ValidationError as err:
            return jsonify(err.messages), 400
        address_check = db.session.query(Parking.opened).filter_by(id=data.parking_id).one_or_none()
        if address_check is None:
            return jsonify({'message': 'Parking not found'}), 404
        elif address_check[0] is False:
            return jsonify({'message': 'Parking is closed'}), 400
        else:
            new_place = ClientParking(
                client_id=data.client_id,
                parking_id=data.parking_id,
                time_in=datetime.datetime.now()
            )
            try:
                db.session.add(new_place)
                db.session.commit()
            except Exception as e:
                db.session.rollback()
                return jsonify({'message': str(e)}), 500
            try:
                parking = Parking.query.get(data.parking_id)
                if parking is None:
                    return jsonify({'message': 'Parking not found'}), 404
                parking.count_available_places -= 1
                db.session.commit()
            except Exception as e:
                db.session.rollback()
                return jsonify({'message': str(e)}), 500
            return jsonify({"message": "Parking updated successfully"}), 201
    elif request.method == 'DELETE':
        parking_data = request.get_json()
        schema = ParkingOutSchema()
        try:
            data = schema.load(parking_data)
        except ValidationError as err:
            return jsonify(err.messages), 400
        client_parking = (db.session.query(ClientParking)
                          .filter_by(parking_id=data.parking_id,
                                     client_id=data.client_id,
                                     time_out=None)).first()
        if not client_parking:
            return jsonify({"error": "Client is not found on the parking or already exited"}), 404
        client_card = db.session.query(Client).filter_by(id=data.client_id).one_or_none()
        if client_card.credit_card is None:
            return jsonify({"error": "Client not have credit card"}), 404

        parking = Parking.query.get(data.parking_id)
        if parking is None:
            return jsonify({'message': 'Parking not found'}), 404
        parking.count_available_places += 1
        client_parking.time_out = datetime.datetime.now()
        try:
            db.session.commit()
        except Exception as e:
            db.session.rollback()
            return jsonify({'message': str(e)}), 500

        return jsonify({"message": "Client exited successfully",
                        "data": {
                            "client_id": client_parking.client_id,
                            "parking_id": client_parking.parking_id,
                            "time_in": client_parking.time_in,
                            "time_out": client_parking.time_out,
                            "available_places": parking.count_available_places
                        }
                        }), 200
