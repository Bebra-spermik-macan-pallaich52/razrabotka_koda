import requests
import json
from core.config import *

class AuthService:
    def __init__(self,token: str | None = None):
        self.base_url = f"{BASE_URL}"
        self.timeout = TIMEOUT
        self.token = token
        self.session = requests.Session()

    def _headers(self) -> dict:
        headers = {"Content-Type": "application/json"}
        if self.token:
            headers["Authorization"] = f"Token {self.token}"
        return headers

    def _log(self, method: str, url: str, status: int, body):
        print(f"[{method}] {url} -> {status}")
        try:
            print(json.dumps(body, ensure_ascii=False, indent=2))
        except (TypeError, ValueError):
            print(body)

    def _request(self, method: str, path: str, payload: dict = None):
        url = f"{self.base_url}{path}"
        response = self.session.request(
            method=method,
            url=url,
            headers=self._headers(),
            json=payload,
            timeout=self.timeout,
        )
        try:
            body = response.json()
        except ValueError:
            body = response.text

        log_body = "[ответ скрыт]" if path == "/users/obtain-token" else body
        self._log(method, url, response.status_code, log_body)
        response.raise_for_status()
        return body

    def auth(self, data):
        url = f"/users/obtain-token"
        response = self._request("POST", url, data)
        self.token = response.get("token")
        if not self.token:
            raise RuntimeError("Не удалось получить токен пользователя")
        return self.token
