
import requests

from config.config import BASE_URL


class AirportClient:

    def __init__(self, token=None):
        self.base_url = BASE_URL
        self.session = requests.Session()

        self.session.headers.update({
            "Accept": "application/vnd.api+json"
        })

        if token:
            self.set_token(token)

    # Mengatur autentikasi token
    def set_token(self, token):
        self.session.headers.update({
            "Authorization": f"Bearer token={token}"
        })

    # Fungsi utama untuk mengirim request
    def request(self, method, endpoint, **kwargs):
        url = f"{self.base_url}/{endpoint.lstrip('/')}"

        return self.session.request(
            method=method,
            url=url,
            timeout=15,
            **kwargs
        )

    # 1. GET /airports
    def get_airports(self, **kwargs):
        return self.request(
            "GET",
            "/airports",
            **kwargs
        )

    # 2. GET /airports/:id
    def get_airport(self, airport_id, **kwargs):
        return self.request(
            "GET",
            f"/airports/{airport_id}",
            **kwargs
        )

    # 3. POST /airports/distance
    def calculate_distance(self, payload, **kwargs):
        return self.request(
            "POST",
            "/airports/distance",
            data=payload,
            **kwargs
        )

    # 4. POST /tokens
    def generate_token(self, payload, **kwargs):
        return self.request(
            "POST",
            "/tokens",
            data=payload,
            **kwargs
        )

    # 5. GET /favorites
    def get_favorites(self, **kwargs):
        return self.request(
            "GET",
            "/favorites",
            **kwargs
        )

    # 6. GET /favorites/:id
    def get_favorite(self, favorite_id, **kwargs):
        return self.request(
            "GET",
            f"/favorites/{favorite_id}",
            **kwargs
        )

    # 7. POST /favorites
    def create_favorite(self, payload, **kwargs):
        return self.request(
            "POST",
            "/favorites",
            data=payload,
            **kwargs
        )

    # 8. PATCH /favorites/:id
    def update_favorite(self, favorite_id, payload, **kwargs):
        return self.request(
            "PATCH",
            f"/favorites/{favorite_id}",
            data=payload,
            **kwargs
        )

    # 9. DELETE /favorites/:id
    def delete_favorite(self, favorite_id, **kwargs):
        return self.request(
            "DELETE",
            f"/favorites/{favorite_id}",
            **kwargs
        )

    # 10. DELETE /favorites/clear_all
    def clear_all_favorites(self, **kwargs):
        return self.request(
            "DELETE",
            "/favorites/clear_all",
            **kwargs
        )

    # Menutup session
    def close(self):
        self.session.close()
