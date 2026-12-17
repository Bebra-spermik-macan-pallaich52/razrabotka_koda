from .auth_service import AuthService


class Insurants(AuthService):
    def post_insurant(self, payload: dict) -> dict:
        return self._request("POST", '/insured_objects/insurants/natural_persons', payload=payload)

    def watch_insurant(self, person: str) -> dict:
        return self._request("GET", f'/insured_objects/insurants/{person}')

    def update_insurant(self, person: str, payload: dict) -> dict:
        return self._request("PATCH", f'/insured_objects/insurants/{person}', payload=payload)

