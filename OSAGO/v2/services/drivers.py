from .auth_service import AuthService


class Drivers(AuthService):
    def post_driver(self, payload: dict) -> dict:
        path = '/insured_objects/drivers'
        return self._request("POST", path, payload=payload)

    def watch_driver(self, driver_id: str) -> dict:
        path = f'/insured_objects/drivers/{driver_id}'
        return self._request("GET", path)

