import allure


@allure.feature("Airport")
@allure.story("Get All Airports")
def test_get_airports(public_client):

    response = public_client.get_airports()

    assert response.status_code == 200

    json_response = response.json()

    assert "data" in json_response
    assert isinstance(json_response["data"], list)


@allure.feature("Airport")
@allure.title("Negative - Simulate server error")
def test_get_airports_server_error(public_client):

    response = public_client.get_airports(
        headers={"X-Simulate": "server-error"}
    )

    assert response.status_code == 500