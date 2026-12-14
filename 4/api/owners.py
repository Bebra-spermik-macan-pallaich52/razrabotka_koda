import requests
from core.config import *
from .auth_service import *

class Owners(AuthService):
    def get_owner (self, id_owner:str):
        return self._request("GET",f"/insured_objects/owners/{id_owner}")

    def post_owner(self,payload: dict) -> dict:
        return self._request("POST", "/insured_objects/owners/natural_persons", payload)
