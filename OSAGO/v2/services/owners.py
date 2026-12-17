from .auth_service import AuthService


class Owners(AuthService):
    def post_owner(self, payload: dict) -> dict:
        path = '/insured_objects/owners/natural_persons'
        return self._request("POST", path, payload=payload)

    def watch_owner(self, person: str) -> dict:
        path = f'/insured_objects/owners/{person}'
        return self._request("GET", path)

    def update_owner(self, person: str, payload: dict) -> dict:
        path = f'/insured_objects/owners/{person}'
        return self._request("PATCH", path, payload=payload)

