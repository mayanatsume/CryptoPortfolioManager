import os
import time
import tweepy
from dotenv import load_dotenv
from config import DEMO
from demo_data import price, history, NEWS
from api_client import APIClient  # Certifique-se de que o arquivo esteja no mesmo diretório ou no path

# Carregar variáveis de ambiente
load_dotenv()

class APIManager:
    # Configurações das URLs (você pode manter ou puxar de variáveis de ambiente)
    BASE_URL_COINGECKO = os.getenv("COINGECKO_BASE_URL", "https://api.coingecko.com/api/v3")
    BASE_URL_CRYPTOPANIC = os.getenv("CRYPTOPANIC_BASE_URL", "https://cryptopanic.com/api/v1/posts/")
    BASE_URL_CMC = os.getenv("CMC_BASE_URL", "https://pro-api.coinmarketcap.com/v1")
    cache = {}
    cache_expiry = 300  # Cache de 5 minutos

    # Configurações do Twitter
    TWITTER_API_KEY = os.getenv("TWITTER_API_KEY")
    TWITTER_API_SECRET = os.getenv("TWITTER_API_SECRET")
    BEARER_TOKEN = os.getenv("TWITTER_BEARER_TOKEN")  # Configure essa variável no seu ambiente

    # Instanciar clientes para cada serviço
    coingecko_client = APIClient(base_url=BASE_URL_COINGECKO)
    cryptopanic_client = APIClient(base_url=BASE_URL_CRYPTOPANIC)
    cmc_client = APIClient(base_url=BASE_URL_CMC)

    @staticmethod
    def obter_preco(moeda):
        if DEMO:
            return price(moeda)
        if moeda in APIManager.cache and time.time() - APIManager.cache[moeda].get("timestamp", 0) < APIManager.cache_expiry:
            return APIManager.cache[moeda]["preco"]

        endpoint = "/simple/price"
        params = {"ids": moeda, "vs_currencies": "usd"}
        data = APIManager.coingecko_client.get(endpoint, params=params)
        if data and moeda in data and "usd" in data[moeda]:
            preco = data[moeda]["usd"]
            APIManager.cache[moeda] = {"preco": preco, "timestamp": time.time()}
            return preco
        else:
            print(f"Erro: dados inválidos para moeda '{moeda}'. Dados recebidos: {data}")
            return None

    @staticmethod
    def obter_preco_historico(moeda):
        if DEMO:
            return history(moeda)
        if moeda in APIManager.cache and "historico" in APIManager.cache[moeda]:
            return APIManager.cache[moeda]["historico"]

        endpoint = f"/coins/{moeda}/market_chart"
        params = {"vs_currency": "usd", "days": 7}
        data = APIManager.coingecko_client.get(endpoint, params=params)
        if data and "prices" in data:
            historico = [point[1] for point in data["prices"]]
            if moeda not in APIManager.cache:
                APIManager.cache[moeda] = {}
            APIManager.cache[moeda]["historico"] = historico
            return historico
        else:
            print(f"Erro ao obter histórico para moeda '{moeda}'. Dados recebidos: {data}")
            return []

    @staticmethod
    def buscar_noticias_cripto():
        if DEMO:
            return {"results": [{"title": title} for title in NEWS]}
        # Usando a API do CryptoPanic
        api_key = os.getenv("CRYPTOPANIC_API_KEY")
        if not api_key:
            return None
        params = {"auth_token": api_key, "currencies": "BTC,ETH,SOL"}
        data = APIManager.cryptopanic_client.get("", params=params)
        if data:
            return data
        else:
            print("Erro ao buscar notícias no CryptoPanic.")
            return None

    @staticmethod
    def buscar_top_criptomoedas(limit=10):
        api_key = os.getenv("CMC_API_KEY") or os.getenv("COINMARKETCAP_API_KEY")
        if DEMO or not api_key:
            return []
        headers = {"X-CMC_PRO_API_KEY": api_key}
        endpoint = "/cryptocurrency/listings/latest"
        data = APIManager.cmc_client.get(endpoint, params={"limit": limit}, headers=headers)
        if data and "data" in data:
            return data["data"]
        else:
            print("Erro ao buscar top moedas no CoinMarketCap.")
            return None

    @staticmethod
    def buscar_tweets(palavras_chave, quantidade=20):
        # Configurar autenticação do Twitter com Tweepy
        if DEMO or not APIManager.BEARER_TOKEN:
            return []
        client = tweepy.Client(bearer_token=APIManager.BEARER_TOKEN)
        try:
            query = f"{palavras_chave} -is:retweet lang:en"
            tweets = client.search_recent_tweets(query=query, max_results=quantidade)
            resultados = []
            if tweets.data:
                for tweet in tweets.data:
                    resultados.append(tweet.text)
            return resultados
        except Exception as e:
            print(f"Erro ao buscar tweets: {e}")
            return None
