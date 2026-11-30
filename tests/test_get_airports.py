import allure


@allure.feature("Airport")
@allure.story("Get All Airports")
def test_get_airports(public_client):

    response = public_client.get_airports()
    print("\n[POSITIVE TEST - GET ALL AIRPORTS]")
    print("Status Code:", response.status_code)
    print("Response Body:", response.text)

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
    print("\n[NEGATIVE TEST - SIMULATE SERVER ERROR]")
    print("Status Code:", response.status_code)
    print("Response Body:", response.text)

    assert response.status_code == 500