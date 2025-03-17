import pytest

@pytest.mark.parametrize("route", ["/clients", "/clients/1"])
def test_get_method(client, route):
    response = client.get(route)
    assert response.status_code == 200
