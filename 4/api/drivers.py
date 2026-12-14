import requests
from core.config import *
from .auth_service import *

class Drivers(AuthService):
    def post_driver(self, payload: dict) -> dict:
        return self._request("POST", "/insured_objects/drivers", payload)

    def watch_driver(self, driver_id: str) -> dict:
        return self._request("GET", f"/insured_objects/drivers/{driver_id}")

    def update_driver(self, driver_id: str, payload: dict) -> dict:
        return self._request("PATCH", f"/insured_objects/drivers/{driver_id}", payload)

    def post_insurant(self, payload: dict) -> dict:
        return self._request("POST", "/insured_objects/insurants/natural_persons", payload)

    def post_car(self, payload: dict) -> dict:
        return self._request("POST", "/insured_objects/cars", payload)

    def post_insured_object(self, payload: dict) -> dict:
        return self._request("POST", "/insured_objects/", payload)

    def post_agreement_calc(self, payload: dict) -> dict:
        return self._request("POST", "/agreements/calculations", payload)
