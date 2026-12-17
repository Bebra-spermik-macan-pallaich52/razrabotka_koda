from .auth_service import AuthService


class Owners(AuthService):
    def post_owner(self, payload: dict) -> dict:
        endpoint = '/insured_objects/owners/natural_persons'
        options = {"payload": payload}
        return self._request("POST", endpoint, **options)

    def watch_owner(self, person: str) -> dict:
        endpoint = f'/insured_objects/owners/{person}'
        options = {}
        return self._request("GET", endpoint, **options)

    def update_owner(self, person: str, payload: dict) -> dict:
        endpoint = f'/insured_objects/owners/{person}'
        options = {"payload": payload}
        return self._request("PATCH", endpoint, **options)

