from .auth_service import AuthService


class Agreements(AuthService):
    def post_agreement_calc(self, payload: dict) -> dict:
        return self._request("POST", '/agreements/calculations', payload=payload)

    def watch_agreements(self, params: dict = None) -> dict:
        return self._request("GET", '/agreements', params=params)

    def update_agreement(self, agreement_id: str, payload: dict) -> dict:
        return self._request("PATCH", f'/agreements/{agreement_id}', payload=payload)

