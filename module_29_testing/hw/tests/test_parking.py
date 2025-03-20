import pytest
from ..app.models import Parking

def test_create_parking(client, db):
    response = client.post('/parkings', json={"address": "New Test Parking",
        "count_places": 20})

    assert response.status_code == 201
    assert response.json["message"] == "Parking created successfully"
    parking = db.session.query(Parking).filter_by(address="New Test Parking").first()
    assert parking is not None
    assert parking.count_places == 20
    assert parking.count_available_places == 20
