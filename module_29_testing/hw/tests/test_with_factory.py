from .factories import ClientFactory, ParkingFactory
from ..app.models import Client, Parking


def test_create_client(client, app, db):
    test_client = ClientFactory.build()
    response = client.post('/clients', json={
        "name": test_client.name,
        "surname": test_client.surname,
        "credit_card": test_client.credit_card,
        "car_number": test_client.car_number
    }
                           )
    db.session.commit()
    assert response.status_code == 201
    assert response.json['message'] == "Client created"
    client = db.session.query(Client).filter_by(name=test_client.name).first()
    assert client.name == test_client.name
    assert client.surname == test_client.surname
    assert client.credit_card == test_client.credit_card
    assert client.car_number == test_client.car_number

def test_create_parking(client, app, db):
    test_parking = ParkingFactory.build()
    response = client.post('/parkings', json={
        "address": test_parking.address,
        "count_places": test_parking.count_places
    }
                           )
    db.session.commit()
    assert response.status_code == 201
    assert response.json['message'] == "Parking created successfully"
    parking = db.session.query(Parking).filter_by(address=test_parking.address).first()
    assert parking.address == test_parking.address
    assert parking.count_places == test_parking.count_places
    assert parking.count_available_places == test_parking.count_available_places
