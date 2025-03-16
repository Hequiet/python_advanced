from dataclasses import dataclass

from . import db


class Client(db.Model):
    __tablename__ = 'client'
    id = db.Column(db.Integer, primary_key=True, nullable=False)
    name = db.Column(db.String(50), nullable=False)
    surname = db.Column(db.String(50), nullable=False)
    credit_card = db.Column(db.String(50))
    car_number = db.Column(db.String(10))

    def to_dict(self):
        return {'Client id': self.id,
                'Client name': self.name,
                'Client surname': self.surname,
                "Client credit card": self.credit_card,
                "Client car number": self.car_number
                }

    def __repr__(self):
        return (f"Client id: {self.id}, "
                f"Client name: {self.name}, "
                f"Client surname: {self.surname}, "
                f"Client credit card: {self.credit_card}, "
                f"Client car number: {self.car_number}")


class Parking(db.Model):
    __tablename__ = 'parking'
    id = db.Column(db.Integer, primary_key=True, nullable=False)
    address = db.Column(db.String(100), nullable=False)
    opened = db.Column(db.Boolean, default=True)
    count_places = db.Column(db.Integer, nullable=False)
    count_available_places = db.Column(db.Integer, nullable=False)

    def update_opened_status(self):
        self.opened = self.count_available_places > 0
        return self.opened

    def __repr__(self):
        return f'<Parking {self.id}, {self.address}>'


class ClientParking(db.Model):
    id = db.Column(db.Integer, primary_key=True, nullable=False)
    client_id = db.Column(db.Integer, db.ForeignKey('client.id'), nullable=False)
    parking_id = db.Column(db.Integer, db.ForeignKey('parking.id'), nullable=False)
    time_in = db.Column(db.DateTime)
    time_out = db.Column(db.DateTime)

    def __repr__(self):
        return f'<ClientParking {self.id}, {self.parking_id}>'


def get_clients_in_parking(parking_id):
    return ClientParking.query.filter_by(parking_id=parking_id, time_out=None).first()


def get_client_in_client_table(client_id):
    return Client.query.filter_by(id=client_id).first()
