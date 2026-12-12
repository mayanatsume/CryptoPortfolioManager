import os
import requests
import logging

# Configure um log simples (você pode ajustar conforme necessário)
logging.basicConfig(level=logging.INFO)

class APIClient:
    def __init__(self, base_url=None, timeout=10):
        # Use a variável de ambiente ou valor default
        self.base_url = base_url or os.getenv("COINGECKO_BASE_URL", "https://api.coingecko.com/api/v3")
        self.timeout = timeout

    def get(self, endpoint, params=None, headers=None):
        """
        Realiza uma requisição GET para a API.
        
        :param endpoint: Caminho do endpoint (ex: "/simple/price")
        :param params: Dicionário de parâmetros para a requisição.
        :return: Dados em formato JSON se a requisição for bem-sucedida; caso contrário, None.
        """
        url = f"{self.base_url}{endpoint}"
        try:
            response = requests.get(url, params=params, headers=headers, timeout=self.timeout)
            response.raise_for_status()
            return response.json()
        except requests.RequestException as e:
            logging.error("Falha na API (%s)", type(e).__name__)
            return None
