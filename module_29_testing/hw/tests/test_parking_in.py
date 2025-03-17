from datetime import datetime
from freezegun import freeze_time
import pytest

from ..app.models import ClientParking, Parking

@freeze_time("2023-10-01 10:00:00")
def test_parking_in(client, db):
    response = client.post('/client_parking', json={
        "client_id": 1,
        "parking_id": 1
    })
    assert response.status_code == 201
    assert response.json['message'] == "Parking updated successfully"


    parking = db.session.get(Parking, 1)
    assert parking.count_available_places == 4
    assert parking.opened is True

    parking_client = db.session.get(ClientParking, 1)
    assert parking_client.parking_id == 1
    assert parking_client.client_id == 1

    expected_time = datetime(2023, 10, 1, 10, 0, 0)
    assert parking_client.time_in == expected_time

    assert parking_client.time_out is None