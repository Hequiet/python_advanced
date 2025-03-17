from datetime import datetime

import pytest
from freezegun import freeze_time

from ..app.models import Parking, ClientParking, Client


@freeze_time("2025-10-01 10:00:00")
def test_parking_in(client, db):
    response = client.delete('/client_parking', json={
        "client_id": 1,
        "parking_id": 1
    })
    assert response.status_code == 200
    assert response.json['message'] == "Client exited successfully"

    parking = db.session.get(Parking, 1)
    assert parking.count_available_places == 6

    parking_client = db.session.get(ClientParking, 1)
    expected_time = datetime(2025, 10, 1, 10, 0, 0)
    assert parking_client.time_out == expected_time
    assert parking_client.time_in < parking_client.time_out

    card = db.session.get(Client, 1)
    assert card.credit_card is not None
