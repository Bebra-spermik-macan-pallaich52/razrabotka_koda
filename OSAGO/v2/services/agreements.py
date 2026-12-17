from .auth_service import AuthService


class Agreements(AuthService):
    def post_agreement_calc(self, payload: dict) -> dict:
        path = '/agreements/calculations'
        return self._request("POST", path, payload=payload)

    def watch_agreements(self, params: dict = None) -> dict:
        path = '/agreements'
        return self._request("GET", path, params=params)

    def update_agreement(self, agreement_id: str, payload: dict) -> dict:
        path = f'/agreements/{agreement_id}'
        return self._request("PATCH", path, payload=payload)

