"""
Cliente simples para a API do projeto gestao-ordens-servico.

O bot usa uma conta de servico (a mesma conta admin criada pelo seed
do backend) para consultar ordens e clientes em nome de quem estiver
conversando - quem usa o bot no Telegram nunca ve nem manipula
nenhuma credencial.
"""
import requests

from . import config


class ApiClient:
    def __init__(self):
        self._token = None

    def _login(self):
        resp = requests.post(
            f"{config.API_BASE_URL}/auth/login",
            json={"email": config.API_EMAIL, "password": config.API_PASSWORD},
            timeout=10,
        )
        resp.raise_for_status()
        self._token = resp.json()["token"]

    def _request(self, method, path, **kwargs):
        if not self._token:
            self._login()

        headers = {"Authorization": f"Bearer {self._token}"}
        url = f"{config.API_BASE_URL}{path}"
        resp = requests.request(method, url, headers=headers, timeout=10, **kwargs)

        if resp.status_code == 401:
            # token expirado ou invalido - loga de novo uma vez
            self._login()
            headers = {"Authorization": f"Bearer {self._token}"}
            resp = requests.request(method, url, headers=headers, timeout=10, **kwargs)

        resp.raise_for_status()
        return resp.json()

    def list_clients(self):
        return self._request("GET", "/clients")

    def list_orders(self):
        return self._request("GET", "/orders")

    def find_client_orders(self, search_term):
        search_term = search_term.strip().lower()
        clients = self.list_clients()
        matched = [
            c
            for c in clients
            if search_term in (c.get("name") or "").lower()
            or search_term in (c.get("phone") or "")
        ]

        if not matched:
            return [], []

        client_ids = {c["id"] for c in matched}
        orders = self.list_orders()
        client_orders = [o for o in orders if o.get("client_id") in client_ids]
        return matched, client_orders


api_client = ApiClient()
