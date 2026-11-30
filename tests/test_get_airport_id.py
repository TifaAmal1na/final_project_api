import allure

from data.data import AIRPORT_DATA


@allure.feature("Airport")
@allure.story("Get Airport Detail")
def test_get_airport_id(public_client):

    airport_id = AIRPORT_DATA["valid_airport"]

    response = public_client.get_airport(airport_id)

    assert response.status_code == 200

    json_response = response.json()

    assert json_response["data"]["id"] == airport_id
    assert json_response["data"]["type"] == "airport"


@allure.feature("Airport")
@allure.title("Negative - Get airport with invalid ID")
def test_get_airport_invalid_id(public_client):

    airport_id = AIRPORT_DATA["invalid_airport"]

    response = public_client.get_airport(airport_id)

    assert response.status_code == 404