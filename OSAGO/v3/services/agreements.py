from .auth_service import AuthService


class Agreements(AuthService):
    def post_agreement_calc(self, payload: dict) -> dict:
        result = self._request(method="POST", path='/agreements/calculations', payload=payload)
        return result

    def watch_agreements(self, params: dict = None) -> dict:
        result = self._request(method="GET", path='/agreements', params=params)
        return result

    def update_agreement(self, agreement_id: str, payload: dict) -> dict:
        result = self._request(method="PATCH", path=f'/agreements/{agreement_id}', payload=payload)
        return result

