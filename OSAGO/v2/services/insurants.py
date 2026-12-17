from .auth_service import AuthService


class Insurants(AuthService):
    def post_insurant(self, payload: dict) -> dict:
        path = '/insured_objects/insurants/natural_persons'
        return self._request("POST", path, payload=payload)

    def watch_insurant(self, person: str) -> dict:
        path = f'/insured_objects/insurants/{person}'
        return self._request("GET", path)

    def update_insurant(self, person: str, payload: dict) -> dict:
        path = f'/insured_objects/insurants/{person}'
        return self._request("PATCH", path, payload=payload)

