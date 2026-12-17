from .auth_service import AuthService


class Drivers(AuthService):
    def post_driver(self, payload: dict) -> dict:
        return self._request("POST", '/insured_objects/drivers', payload=payload)

    def watch_driver(self, driver_id: str) -> dict:
        return self._request("GET", f'/insured_objects/drivers/{driver_id}')

