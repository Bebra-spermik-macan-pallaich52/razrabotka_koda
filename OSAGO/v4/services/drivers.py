from .auth_service import AuthService


class Drivers(AuthService):
    def post_driver(self, payload: dict) -> dict:
        endpoint = '/insured_objects/drivers'
        options = {"payload": payload}
        return self._request("POST", endpoint, **options)

    def watch_driver(self, driver_id: str) -> dict:
        endpoint = f'/insured_objects/drivers/{driver_id}'
        options = {}
        return self._request("GET", endpoint, **options)

