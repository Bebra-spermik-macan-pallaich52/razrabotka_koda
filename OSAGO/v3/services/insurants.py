from .auth_service import AuthService


class Insurants(AuthService):
    def post_insurant(self, payload: dict) -> dict:
        result = self._request(method="POST", path='/insured_objects/insurants/natural_persons', payload=payload)
        return result

    def watch_insurant(self, person: str) -> dict:
        result = self._request(method="GET", path=f'/insured_objects/insurants/{person}')
        return result

    def update_insurant(self, person: str, payload: dict) -> dict:
        result = self._request(method="PATCH", path=f'/insured_objects/insurants/{person}', payload=payload)
        return result

