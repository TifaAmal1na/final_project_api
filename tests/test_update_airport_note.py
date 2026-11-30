import allure

from data.data import FAVORITE_DATA


@allure.feature("Favorite")
@allure.story("Update Favorite Note")
def test_update_airport_note(api_client, created_favorite):

    payload = {
        "note": FAVORITE_DATA["updated_note"]
    }

    response = api_client.update_favorite(
        created_favorite,
        payload
    )

    assert response.status_code == 200

    json_response = response.json()

    assert (
        json_response["data"]["attributes"]["note"]
        == FAVORITE_DATA["updated_note"]
    )


@allure.feature("Favorite")
@allure.title("Negative - Update favorite with invalid ID")
def test_update_airport_note_invalid_id(api_client):

    response = api_client.update_favorite(
        "999999999",
        {"note": "Updated note"}
    )

    assert response.status_code == 404


@allure.feature("Favorite")
@allure.title("Negative - Update favorite without token")
def test_update_airport_note_unauthorized(
    public_client,
    created_favorite
):

    response = public_client.update_favorite(
        created_favorite,
        {"note": "Unauthorized update"}
    )

    assert response.status_code == 401