
import json
import pytest
import allure

from config.config import API_EMAIL, API_PASSWORD
from data.data import LOGIN_DATA


def attach_response(response, name, hide_token=False):
    """
    Menampilkan dan melampirkan response ke Allure.
    Token akan disamarkan jika hide_token=True.
    """

    try:
        response_body = response.json()

        if hide_token and "token" in response_body:
            response_body["token"] = "***REDACTED***"

        formatted_response = json.dumps(
            response_body,
            indent=4,
            ensure_ascii=False
        )

    except ValueError:
        formatted_response = response.text

    print("\nStatus Code:", response.status_code)
    print("Response Body:", formatted_response)

    allure.attach(
        formatted_response,
        name=name,
        attachment_type=allure.attachment_type.JSON
        if formatted_response.startswith("{")
        else allure.attachment_type.TEXT
    )


@allure.feature("Authentication")
@allure.story("Generate Token")
@allure.title("Positive - Generate token using valid credentials")
def test_post_token_using_valid_data(public_client):

    if not API_EMAIL or not API_PASSWORD:
        pytest.skip("Email atau password belum diatur di .env")

    payload = {
        "email": API_EMAIL,
        "password": API_PASSWORD
    }

    response = public_client.generate_token(payload)

    print("\n[POSITIVE TEST - GENERATE TOKEN]")

    # Token disamarkan pada terminal dan Allure.
    attach_response(
        response,
        name="Valid Token Response",
        hide_token=True
    )

    assert response.status_code == 200

    json_response = response.json()

    assert "token" in json_response
    assert json_response["token"] is not None
    assert isinstance(json_response["token"], str)
    assert len(json_response["token"]) > 0


@allure.feature("Authentication")
@allure.story("Generate Token")
@allure.title("Negative - Login without email")
def test_post_token_without_email(public_client):

    payload = {
        "password": API_PASSWORD or "dummy_password"
    }

    response = public_client.generate_token(payload)

    print("\n[NEGATIVE TEST - LOGIN WITHOUT EMAIL]")

    attach_response(
        response,
        name="Login Without Email Response"
    )

    assert response.status_code == 401


@allure.feature("Authentication")
@allure.story("Generate Token")
@allure.title("Negative - Login using invalid credentials")
def test_post_token_using_invalid_data(public_client):

    payload = LOGIN_DATA["invalid_user"]

    response = public_client.generate_token(payload)

    print("\n[NEGATIVE TEST - INVALID CREDENTIALS]")

    attach_response(
        response,
        name="Invalid Credentials Response"
    )

    assert response.status_code == 401
