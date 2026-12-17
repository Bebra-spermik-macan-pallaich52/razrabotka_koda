from .auth_service import AuthService


class Cars(AuthService):
    def post_car(self, payload: dict) -> dict:
        endpoint = '/insured_objects/cars'
        options = {"payload": payload}
        return self._request("POST", endpoint, **options)

    def watch_car(self, car_id: str) -> dict:
        endpoint = f'/insured_objects/cars/{car_id}'
        options = {}
        return self._request("GET", endpoint, **options)

    def update_car(self, car_id: str, payload: dict) -> dict:
        endpoint = f'/insured_objects/cars/{car_id}'
        options = {"payload": payload}
        return self._request("PATCH", endpoint, **options)

