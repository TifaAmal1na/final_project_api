import pytest
import allure

from config.config import API_EMAIL, API_PASSWORD
from data.data import LOGIN_DATA


@allure.feature("Authentication")
@allure.story("Generate Token")
def test_post_token_using_valid_data(public_client):

    if not API_EMAIL or not API_PASSWORD:
        pytest.skip("Email atau password belum diatur di .env")

    payload = {
        "email": API_EMAIL,
        "password": API_PASSWORD
    }

    response = public_client.generate_token(payload)

    assert response.status_code == 200

    json_response = response.json()

    assert json_response.get("token") is not None


@allure.feature("Authentication")
@allure.title("Negative - Invalid credentials")
def test_post_token_using_invalid_data(public_client):

    payload = LOGIN_DATA["invalid_user"]

    response = public_client.generate_token(payload)

    assert response.status_code == 401


@allure.feature("Authentication")
@allure.title("Negative - Empty credentials")
def test_post_token_using_empty_data(public_client):

    response = public_client.generate_token({})

    assert response.status_code == 422