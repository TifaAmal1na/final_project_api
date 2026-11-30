import allure


@allure.feature("Favorite")
@allure.story("Get Favorite Detail")
def test_get_favorite_id(api_client, created_favorite):

    response = api_client.get_favorite(created_favorite)
    print("\n[POSITIVE TEST - GET FAVORITE DETAIL]")
    print("Status Code:", response.status_code)
    print("Response Body:", response.text)

    assert response.status_code == 200

    json_response = response.json()

    assert json_response["data"]["id"] == str(created_favorite)


@allure.feature("Favorite")
@allure.title("Negative - Get favorite with invalid ID")
def test_get_favorite_invalid_id(api_client):

    response = api_client.get_favorite("999999999")
    print("\n[NEGATIVE TEST - GET FAVORITE WITH INVALID ID]")
    print("Status Code:", response.status_code)
    print("Response Body:", response.text)
    
    assert response.status_code == 404


@allure.feature("Favorite")
@allure.title("Negative - Get favorite without token")
def test_get_favorite_unauthorized(
    public_client,
    created_favorite
):

    response = public_client.get_favorite(created_favorite)

    assert response.status_code == 401