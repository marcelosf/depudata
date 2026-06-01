import dagster as dg
import requests
from urllib.parse import urljoin


class CamaraAPIResource(dg.ConfigurableResource):
    api_url: str

    def _get_headers(self) -> dict:
        return {
            "User-Agent": "Mozilla/5.0 (X11; Linux x86_64; rv:128.0) Gecko/20100101 Firefox/128.0",
            "Accept": "application/json, text/plain, */*",
            "Accept-Language": "pt-BR,pt;q=0.9,en-US;q=0.8,en;q=0.7",
            "Accept-Encoding": "gzip, deflate, br",
            "Connection": "keep-alive",
        }

    def _make_request(self, params: dict, api_endpoint: str):
        url = urljoin(self.api_url, api_endpoint)
        headers = self._get_headers()
        response = requests.get(url=url, params=params, headers=headers)
        return response

    def get_deputados(self, context: dg.AssetExecutionContext):
        api_endpoint = "deputados"
        params = {
            "ordem": "ASC",
            "ordenarPor": "nome",
        }
        try:
            deputados = self._make_request(params=params, api_endpoint=api_endpoint)
            return deputados.json()
        except Exception as e:
            context.log.error(f"Cant extract deputados data: {e}")
