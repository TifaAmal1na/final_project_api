import allure

from data.data import FAVORITE_DATA


@allure.feature("Favorite")
@allure.story("Create Favorite")
def test_create_favorite_airport(api_client):

    payload = {
        "airport_id": FAVORITE_DATA["airport_id"],
        "note": FAVORITE_DATA["note"]
    }

    response = api_client.create_favorite(payload)

    assert response.status_code == 201

    favorite_id = response.json()["data"]["id"]

    # Cleanup
    delete_response = api_client.delete_favorite(favorite_id)

    assert delete_response.status_code == 204


@allure.feature("Favorite")
@allure.title("Negative - Create favorite without airport ID")
def test_create_favorite_without_airport_id(api_client):

    response = api_client.create_favorite({
        "note": "Favorite without airport ID"
    })

    assert response.status_code == 422


@allure.feature("Favorite")
@allure.title("Negative - Create favorite without token")
def test_create_favorite_unauthorized(public_client):

    response = public_client.create_favorite({
        "airport_id": "NRT",
        "note": "Unauthorized favorite"
    })

    assert response.status_code == 401