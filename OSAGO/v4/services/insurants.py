from .auth_service import AuthService


class Insurants(AuthService):
    def post_insurant(self, payload: dict) -> dict:
        endpoint = '/insured_objects/insurants/natural_persons'
        options = {"payload": payload}
        return self._request("POST", endpoint, **options)

    def watch_insurant(self, person: str) -> dict:
        endpoint = f'/insured_objects/insurants/{person}'
        options = {}
        return self._request("GET", endpoint, **options)

    def update_insurant(self, person: str, payload: dict) -> dict:
        endpoint = f'/insured_objects/insurants/{person}'
        options = {"payload": payload}
        return self._request("PATCH", endpoint, **options)

