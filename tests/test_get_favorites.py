
import allure


@allure.feature("Favorite")
@allure.story("Get All Favorites")
@allure.title("Positive - Get all favorite airports")
def test_get_favorites(api_client):

    response = api_client.get_favorites()

    print("\n[POSITIVE TEST - GET ALL FAVORITES]")
    print("Status Code:", response.status_code)
    print("Response Body:", response.text)

    allure.attach(
        response.text,
        name="Success Response",
        attachment_type=allure.attachment_type.JSON
    )

    assert response.status_code == 200

    json_response = response.json()

    assert "data" in json_response
    assert isinstance(json_response["data"], list)


@allure.feature("Favorite")
@allure.story("Get All Favorites")
@allure.title("Negative - Get favorites without token")
def test_get_favorites_unauthorized(public_client):

    response = public_client.get_favorites()

    print("\n[NEGATIVE TEST - WITHOUT TOKEN]")
    print("Status Code:", response.status_code)
    print("Response Body:", response.text)

    allure.attach(
        response.text,
        name="Unauthorized Response",
        attachment_type=allure.attachment_type.JSON
    )

    assert response.status_code == 401
