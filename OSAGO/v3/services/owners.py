from .auth_service import AuthService


class Owners(AuthService):
    def post_owner(self, payload: dict) -> dict:
        result = self._request(method="POST", path='/insured_objects/owners/natural_persons', payload=payload)
        return result

    def watch_owner(self, person: str) -> dict:
        result = self._request(method="GET", path=f'/insured_objects/owners/{person}')
        return result

    def update_owner(self, person: str, payload: dict) -> dict:
        result = self._request(method="PATCH", path=f'/insured_objects/owners/{person}', payload=payload)
        return result

