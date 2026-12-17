from .auth_service import AuthService


class InsuredObjects(AuthService):
    def post_insured_object(self, payload: dict) -> dict:
        path = '/insured_objects/'
        return self._request("POST", path, payload=payload)

    def watch_insured_object(self, object_id: str) -> dict:
        path = f'/insured_objects/{object_id}'
        return self._request("GET", path)

