from .auth_service import AuthService


class Owners(AuthService):
    def post_owner(self, payload: dict) -> dict:
        return self._request("POST", '/insured_objects/owners/natural_persons', payload=payload)

    def watch_owner(self, person: str) -> dict:
        return self._request("GET", f'/insured_objects/owners/{person}')

    def update_owner(self, person: str, payload: dict) -> dict:
        return self._request("PATCH", f'/insured_objects/owners/{person}', payload=payload)

