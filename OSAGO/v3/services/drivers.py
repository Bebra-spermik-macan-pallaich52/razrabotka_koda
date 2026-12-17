from .auth_service import AuthService


class Drivers(AuthService):
    def post_driver(self, payload: dict) -> dict:
        result = self._request(method="POST", path='/insured_objects/drivers', payload=payload)
        return result

    def watch_driver(self, driver_id: str) -> dict:
        result = self._request(method="GET", path=f'/insured_objects/drivers/{driver_id}')
        return result

