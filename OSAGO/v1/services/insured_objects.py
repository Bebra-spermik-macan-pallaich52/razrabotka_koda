from .auth_service import AuthService


class InsuredObjects(AuthService):
    def post_insured_object(self, payload: dict) -> dict:
        return self._request("POST", '/insured_objects/', payload=payload)

    def watch_insured_object(self, object_id: str) -> dict:
        return self._request("GET", f'/insured_objects/{object_id}')

