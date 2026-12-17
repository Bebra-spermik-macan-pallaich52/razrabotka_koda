from .auth_service import AuthService


class InsuredObjects(AuthService):
    def post_insured_object(self, payload: dict) -> dict:
        endpoint = '/insured_objects/'
        options = {"payload": payload}
        return self._request("POST", endpoint, **options)

    def watch_insured_object(self, object_id: str) -> dict:
        endpoint = f'/insured_objects/{object_id}'
        options = {}
        return self._request("GET", endpoint, **options)

