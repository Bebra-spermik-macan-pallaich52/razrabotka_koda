from .auth_service import AuthService


class Agreements(AuthService):
    def post_agreement_calc(self, payload: dict) -> dict:
        endpoint = '/agreements/calculations'
        options = {"payload": payload}
        return self._request("POST", endpoint, **options)

    def watch_agreements(self, params: dict = None) -> dict:
        endpoint = '/agreements'
        options = {"params": params}
        return self._request("GET", endpoint, **options)

    def update_agreement(self, agreement_id: str, payload: dict) -> dict:
        endpoint = f'/agreements/{agreement_id}'
        options = {"payload": payload}
        return self._request("PATCH", endpoint, **options)

