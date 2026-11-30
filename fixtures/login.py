import pytest

from config.config import (
    API_EMAIL,
    API_PASSWORD,
    API_TOKEN
)

from clients.airport_client import AirportClient


@pytest.fixture(scope="session")
def token():

    # Jika token tersedia di .env, gunakan token tersebut
    if API_TOKEN:
        return API_TOKEN

    # Jika tidak ada token, gunakan email dan password
    if not API_EMAIL or not API_PASSWORD:
        pytest.fail(
            "API_EMAIL dan API_PASSWORD belum diatur di .env"
        )

    client = AirportClient()

    try:
        response = client.generate_token({
            "email": API_EMAIL,
            "password": API_PASSWORD
        })

        assert response.status_code == 200, (
            "Gagal mendapatkan token. "
            "Periksa kredensial di file .env."
        )

        token_value = response.json().get("token")

        assert token_value, "Token tidak ditemukan dalam response"

        return token_value

    finally:
        client.close()


@pytest.fixture
def api_client(token):
    """
    API client yang sudah memiliki token.
    Digunakan untuk endpoint yang membutuhkan autentikasi.
    """

    client = AirportClient(token=token)

    yield client

    client.close()


@pytest.fixture
def public_client():
    """
    API client tanpa token.
    Digunakan untuk endpoint publik dan negative test autentikasi.
    """

    client = AirportClient()

    yield client

    client.close()


@pytest.fixture
def created_favorite(api_client):
    """
    Membuat data favorit sebelum test dijalankan.
    Menghapus data tersebut setelah test selesai.
    """

    response = api_client.create_favorite({
        "airport_id": "NRT",
        "note": "Temporary favorite for automation testing"
    })

    assert response.status_code == 201, (
        "Gagal membuat data favorit untuk kebutuhan test"
    )

    favorite_id = response.json()["data"]["id"]

    yield favorite_id

    # Cleanup otomatis
    cleanup_response = api_client.delete_favorite(favorite_id)

    assert cleanup_response.status_code in [204, 404]