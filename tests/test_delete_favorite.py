import allure


@allure.feature("Favorite")
@allure.story("Delete Favorite")
def test_delete_favorite_success(api_client, created_favorite):

    response = api_client.delete_favorite(created_favorite)
    print("\n[POSITIVE TEST - DELETE FAVORITE]")
    print("Status Code:", response.status_code)
    print("Response Body:", response.text)

    assert response.status_code == 204

    detail_response = api_client.get_favorite(created_favorite)

    assert detail_response.status_code == 404


@allure.feature("Favorite")
@allure.title("Negative - Delete favorite with invalid ID")
def test_delete_favorite_invalid_id(api_client):

    response = api_client.delete_favorite("999999999")
    print("\n[NEGATIVE TEST - DELETE FAVORITE WITH INVALID ID]")
    print("Status Code:", response.status_code)
    print("Response Body:", response.text)

    assert response.status_code == 404


@allure.feature("Favorite")
@allure.title("Negative - Delete favorite without token")
def test_delete_favorite_unauthorized(
    public_client,
    created_favorite
):

    response = public_client.delete_favorite(created_favorite)
    print("\n[NEGATIVE TEST - DELETE FAVORITE WITHOUT TOKEN]")
    print("Status Code:", response.status_code)
    print("Response Body:", response.text)

    assert response.status_code == 401