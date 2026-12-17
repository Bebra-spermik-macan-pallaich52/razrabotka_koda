from .auth_service import AuthService


class InsuredObjects(AuthService):
    def post_insured_object(self, payload: dict) -> dict:
        result = self._request(method="POST", path='/insured_objects/', payload=payload)
        return result

    def watch_insured_object(self, object_id: str) -> dict:
        result = self._request(method="GET", path=f'/insured_objects/{object_id}')
        return result

