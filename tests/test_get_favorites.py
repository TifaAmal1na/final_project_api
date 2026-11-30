import allure


@allure.feature("Favorite")
@allure.story("Get All Favorites")
def test_get_favorites(api_client):

    response = api_client.get_favorites()

    assert response.status_code == 200

    json_response = response.json()

    assert "data" in json_response
    assert isinstance(json_response["data"], list)


@allure.feature("Favorite")
@allure.title("Negative - Get favorites without token")
def test_get_favorites_unauthorized(public_client):

    response = public_client.get_favorites()

    assert response.status_code == 401