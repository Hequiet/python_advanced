from datetime import datetime

import pytest
from ..app.models import Client, Parking, ClientParking
from ..app import create_app, db as _db



@pytest.fixture
def app():
    _app = create_app()
    _app.config['TESTING'] = True
    _app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'

    with _app.app_context():

        _db.create_all()
        parking = Parking(address="Test Parking",
                          count_places=10,
                          count_available_places=5)
        _db.session.add(parking)
        client = Client(name="Test Client",
                        surname="Test SurClient",
                        car_number='Test number',
                        credit_card='Test card')
        _db.session.add(client)

        client_parking = ClientParking(client_id=1,
                                       parking_id=1,
                                       time_in=datetime(2023, 10, 1, 10, 0, 0)
                                       )
        _db.session.add(client_parking)
        _db.session.commit()
        yield _app
        _db.drop_all()

@pytest.fixture
def client(app):
    return app.test_client()

@pytest.fixture
def db(app):
    with app.app_context():
        yield _db
        _db.session.rollback()
