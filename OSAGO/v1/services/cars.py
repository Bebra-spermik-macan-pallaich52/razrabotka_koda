from .auth_service import AuthService


class Cars(AuthService):
    def post_car(self, payload: dict) -> dict:
        return self._request("POST", '/insured_objects/cars', payload=payload)

    def watch_car(self, car_id: str) -> dict:
        return self._request("GET", f'/insured_objects/cars/{car_id}')

    def update_car(self, car_id: str, payload: dict) -> dict:
        return self._request("PATCH", f'/insured_objects/cars/{car_id}', payload=payload)

