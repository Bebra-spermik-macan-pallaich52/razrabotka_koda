import requests
from core.config import BASE_URL, USERNAME, PASSWORD


class AuthService:
    def __init__(self):
        self.session = requests.Session()
        self.token = self.obtain_token()
        self.session.headers.update({"Authorization": f"Token {self.token}"})

    def obtain_token(self):
        response = self.session.post(
            BASE_URL + "/users/obtain-token",
            json={"username": USERNAME, "password": PASSWORD},
            timeout=30
        )
        response.raise_for_status()
        return response.json()["token"]

    def _request(self, method, path, payload=None, params=None):
        response = self.session.request(
            method, BASE_URL + path, json=payload, params=params, timeout=30
        )
        response.raise_for_status()
        return response.json()
