import pytest
import allure

from config.config import CLEAR_ALL_ENABLED


@allure.feature("Favorite")
@allure.story("Clear All Favorites")
def test_clear_all_favorite(api_client):

    if not CLEAR_ALL_ENABLED:
        pytest.skip("CLEAR_ALL_ENABLED belum diaktifkan di .env")

    response = api_client.clear_all_favorites()
    print("\n[POSITIVE TEST - CLEAR ALL FAVORITES]")
    print("Status Code:", response.status_code)
    print("Response Body:", response.text)

    assert response.status_code == 204


@allure.feature("Favorite")
@allure.title("Negative - Clear all without token")
def test_clear_all_favorite_unauthorized(public_client):

    response = public_client.clear_all_favorites()
    print("\n[NEGATIVE TEST - CLEAR ALL FAVORITES WITHOUT TOKEN]")
    print("Status Code:", response.status_code)
    print("Response Body:", response.text)

    assert response.status_code == 401