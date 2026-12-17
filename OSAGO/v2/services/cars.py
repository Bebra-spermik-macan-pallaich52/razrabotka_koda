from .auth_service import AuthService


class Cars(AuthService):
    def post_car(self, payload: dict) -> dict:
        path = '/insured_objects/cars'
        return self._request("POST", path, payload=payload)

    def watch_car(self, car_id: str) -> dict:
        path = f'/insured_objects/cars/{car_id}'
        return self._request("GET", path)

    def update_car(self, car_id: str, payload: dict) -> dict:
        path = f'/insured_objects/cars/{car_id}'
        return self._request("PATCH", path, payload=payload)

