from .auth_service import AuthService


class Cars(AuthService):
    def post_car(self, payload: dict) -> dict:
        result = self._request(method="POST", path='/insured_objects/cars', payload=payload)
        return result

    def watch_car(self, car_id: str) -> dict:
        result = self._request(method="GET", path=f'/insured_objects/cars/{car_id}')
        return result

    def update_car(self, car_id: str, payload: dict) -> dict:
        result = self._request(method="PATCH", path=f'/insured_objects/cars/{car_id}', payload=payload)
        return result

