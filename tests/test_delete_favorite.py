import allure


@allure.feature("Favorite")
@allure.story("Delete Favorite")
def test_delete_favorite_success(api_client, created_favorite):

    response = api_client.delete_favorite(created_favorite)

    assert response.status_code == 204

    detail_response = api_client.get_favorite(created_favorite)

    assert detail_response.status_code == 404


@allure.feature("Favorite")
@allure.title("Negative - Delete favorite with invalid ID")
def test_delete_favorite_invalid_id(api_client):

    response = api_client.delete_favorite("999999999")

    assert response.status_code == 404


@allure.feature("Favorite")
@allure.title("Negative - Delete favorite without token")
def test_delete_favorite_unauthorized(
    public_client,
    created_favorite
):

    response = public_client.delete_favorite(created_favorite)

    assert response.status_code == 401