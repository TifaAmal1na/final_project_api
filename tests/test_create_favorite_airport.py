
import allure

from data.data import FAVORITE_DATA


@allure.feature("Favorite")
@allure.story("Create Favorite")
@allure.title("Positive - Create favorite airport")
def test_create_favorite_airport(api_client):

    payload = {
        "airport_id": FAVORITE_DATA["airport_id"],
        "note": FAVORITE_DATA["note"]
    }

    response = api_client.create_favorite(payload)

    print("\n[POSITIVE TEST - CREATE FAVORITE AIRPORT]")
    print("Status Code:", response.status_code)
    print("Response Body:", response.text)

    allure.attach(
        response.text,
        name="Success Response",
        attachment_type=allure.attachment_type.JSON
    )

    assert response.status_code == 201

    favorite_id = response.json()["data"]["id"]

    # Cleanup
    delete_response = api_client.delete_favorite(favorite_id)

    assert delete_response.status_code == 204


@allure.feature("Favorite")
@allure.story("Create Favorite")
@allure.title("Negative - Create favorite without airport ID")
def test_create_favorite_without_airport_id(api_client):

    response = api_client.create_favorite({
        "note": "Favorite without airport ID"
    })

    print("\n[NEGATIVE TEST - WITHOUT AIRPORT ID]")
    print("Status Code:", response.status_code)
    print("Response Body:", response.text)

    allure.attach(
        response.text,
        name="Validation Error Response",
        attachment_type=allure.attachment_type.JSON
    )

    assert response.status_code == 422


@allure.feature("Favorite")
@allure.story("Create Favorite")
@allure.title("Negative - Create favorite without token")
def test_create_favorite_unauthorized(public_client):

    response = public_client.create_favorite({
        "airport_id": "NRT",
        "note": "Unauthorized favorite"
    })

    print("\n[NEGATIVE TEST - WITHOUT TOKEN]")
    print("Status Code:", response.status_code)
    print("Response Body:", response.text)

    allure.attach(
        response.text,
        name="Unauthorized Response",
        attachment_type=allure.attachment_type.JSON
    )

    assert response.status_code == 401
