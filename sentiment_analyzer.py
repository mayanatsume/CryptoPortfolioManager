# sentiment_analyzer.py

import requests
from textblob import TextBlob
from api_manager import APIManager
import os
from config import DEMO
import praw  # Biblioteca para Reddit

class SentimentAnalyzer:
    def __init__(self):
        # Palavras-chave genéricas para buscas
        self.criptomoedas = ["BTC", "ETH", "BNB", "SOL", "ADA", "XRP", "DOGE", "AVAX", "MATIC"]
        self.palavras_chave = ["crypto", "altcoin", "memecoin", "blockchain"]

    def analisar_sentimento_texto(self, texto):
        """
        Analisa o sentimento de um texto usando TextBlob.
        Retorna 'Positivo', 'Negativo' ou 'Neutro'.
        """
        sentimento = TextBlob(texto).sentiment.polarity
        if sentimento > 0:
            return "Positivo"
        elif sentimento < 0:
            return "Negativo"
        else:
            return "Neutro"

    def buscar_e_analisar_noticias(self):
        """
        Busca e analisa notícias do CryptoPanic.
        """
        print("Buscando notícias no CryptoPanic...")
        noticias = APIManager.buscar_noticias_cripto()
        resultados = {"Positivo": {}, "Negativo": {}}

        if noticias and "results" in noticias:
            for item in noticias.get("results", []):
                title = item.get("title", "")
                sentimento = self.analisar_sentimento_texto(title)
                for cripto in self.criptomoedas:
                    if cripto.lower() in title.lower():
                        if sentimento == "Positivo":
                            resultados["Positivo"][cripto] = resultados["Positivo"].get(cripto, 0) + 1
                        elif sentimento == "Negativo":
                            resultados["Negativo"][cripto] = resultados["Negativo"].get(cripto, 0) + 1
        return resultados

    def buscar_e_analisar_reddit(self):
        """
        Busca postagens do Reddit e analisa o sentimento.
        """
        print("Buscando postagens no Reddit...")
        if DEMO:
            return {"Positivo": {"BTC": 6, "ETH": 4, "SOL": 3, "XRP": 2}, "Negativo": {"BTC": 2, "ETH": 1, "SOL": 4, "XRP": 1}}
        if not (os.getenv("REDDIT_CLIENT_ID") and os.getenv("REDDIT_CLIENT_SECRET")):
            return {"Positivo": {}, "Negativo": {}}
        reddit = praw.Reddit(
            client_id=os.getenv("REDDIT_CLIENT_ID"),
            client_secret=os.getenv("REDDIT_CLIENT_SECRET"),
            user_agent=os.getenv("REDDIT_USER_AGENT", "CryptoPortfolioManager/1.0")
        )

        subreddit = reddit.subreddit("cryptocurrency")
        resultados = {"Positivo": {}, "Negativo": {}}

        try:
            for post in subreddit.hot(limit=50):
                title = post.title
                sentimento = self.analisar_sentimento_texto(title)
                for cripto in self.criptomoedas:
                    if cripto.lower() in title.lower():
                        if sentimento == "Positivo":
                            resultados["Positivo"][cripto] = resultados["Positivo"].get(cripto, 0) + 1
                        elif sentimento == "Negativo":
                            resultados["Negativo"][cripto] = resultados["Negativo"].get(cripto, 0) + 1
        except Exception as e:
            print(f"Erro ao buscar Reddit: {type(e).__name__}")
        return resultados

    def buscar_moedas_cmc(self):
        """
        Busca moedas em alta no CoinMarketCap.
        """
        print("Buscando moedas no CoinMarketCap...")
        moedas = APIManager.buscar_top_criptomoedas(limit=10)
        if not moedas:
            return []
        return [moeda['name'] for moeda in moedas]

    def calcular_sentimento_geral(self, resultados):
        """
        Calcula o sentimento geral baseado nas criptomoedas analisadas.
        """
        total_positivo = sum(resultados["Positivo"].values())
        total_negativo = sum(resultados["Negativo"].values())
        return total_positivo - total_negativo

    def combinar_resultados(self, *fontes):
        """
        Combina os resultados de diferentes fontes.
        """
        combinados = {"Positivo": {}, "Negativo": {}}
        for fonte in fontes:
            for sentimento in ["Positivo", "Negativo"]:
                for cripto, count in fonte.get(sentimento, {}).items():
                    combinados[sentimento][cripto] = combinados[sentimento].get(cripto, 0) + count
        return combinados

    def run_analysis(self):
        """
        Executa a análise combinando todas as fontes simultaneamente.
        """
        print("Iniciando análise de sentimentos...")
        resultados_noticias = self.buscar_e_analisar_noticias() or {"Positivo": {}, "Negativo": {}}
        resultados_reddit = self.buscar_e_analisar_reddit() or {"Positivo": {}, "Negativo": {}}

        resultados_combinados = self.combinar_resultados(resultados_noticias, resultados_reddit)

        # Caso todas falhem, buscar CoinMarketCap
        if not resultados_combinados["Positivo"] and not resultados_combinados["Negativo"]:
            print("Nenhuma fonte retornou dados. Buscando CoinMarketCap...")
            moedas_cmc = self.buscar_moedas_cmc()
            for moeda in moedas_cmc:
                resultados_combinados["Positivo"][moeda] = 1
                resultados_combinados["Negativo"][moeda] = 1

        score_geral = self.calcular_sentimento_geral(resultados_combinados)
        todas_criptos = set(resultados_combinados["Positivo"].keys()) | set(resultados_combinados["Negativo"].keys())
        mencoes = [(cripto, resultados_combinados["Positivo"].get(cripto, 0) + resultados_combinados["Negativo"].get(cripto, 0)) for cripto in todas_criptos]
        mencoes.sort(key=lambda x: x[1], reverse=True)

        return {
            "sentiment_score": score_geral,
            "Positivo": resultados_combinados["Positivo"],
            "Negativo": resultados_combinados["Negativo"],
            "trending_cryptos": mencoes
        }

    def buscar_titulos_noticias(self):
        """
        Busca e retorna os títulos das principais notícias de criptomoedas.
        Retorna uma lista de títulos.
        """
        try:
            noticias = APIManager.buscar_noticias_cripto()
            if noticias and "results" in noticias:
                return [noticia["title"] for noticia in noticias["results"]]
            else:
                return []
        except Exception as e:
            print(f"Erro ao buscar títulos de notícias: {e}")
            return []

# Teste do SentimentAnalyzer
if __name__ == "__main__":
    sa = SentimentAnalyzer()
    resultado = sa.run_analysis()
    print("Resultado Final:", resultado)
