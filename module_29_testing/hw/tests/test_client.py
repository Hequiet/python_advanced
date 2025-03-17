import pytest

from ..app.models import Client


def test_create_client(client, db):
    response = client.post('/clients', json={"name": "Test name",
                                            "surname": "Test surname",
                                            "car_number": "Test numb",
                                            "credit_card": "Test card"})
    assert response.status_code == 201
    assert response.json["message"] == "Client created"
    client = db.session.query(Client).filter_by(name="Test name").first()
    assert client.name == "Test name"
    assert client.surname == "Test surname"
    assert client.car_number == "Test numb"
    assert client.credit_card == "Test card"
