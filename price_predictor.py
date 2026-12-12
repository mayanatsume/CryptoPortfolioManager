import numpy as np
from sklearn.linear_model import LinearRegression #Resposta 2a

def prever_tendencia_heuristica(sentimento, limiar_alto=10, limiar_baixo=-10):
    """
    Função heurística simples que retorna uma previsão textual baseada no valor do sentimento.
    
    Se sentimento >= limiar_alto -> 'Alta'
    Se sentimento <= limiar_baixo -> 'Queda'
    Caso contrário -> 'Estável'
    """
    if sentimento >= limiar_alto:
        return "Alta"
    elif sentimento <= limiar_baixo:
        return "Queda"
    else:
        return "Estável"

class PricePredictor:
    """
    Classe que utiliza regressão linear para prever a variação percentual dos preços
    com base no sentimento.
    """
     # Resposta 1a: Aqui aplicamos polimorfismo, pois a classe permite diferentes abordagens 
    # (heurística e ML) para previsão de variação de preço, utilizando a mesma interface.
    def __init__(self):
        self.model = LinearRegression()
        self.treinado = False

    def treinar(self, historico_sentimentos, historico_variacoes):
        """
        Treina o modelo usando dados históricos.
        
        :param historico_sentimentos: lista de valores numéricos de sentimento.
        :param historico_variacoes: lista de variações percentuais dos preços.
        """
        X = np.array(historico_sentimentos).reshape(-1, 1)
        y = np.array(historico_variacoes)
        self.model.fit(X, y)
        self.treinado = True

    def prever_variacao(self, sentimento):
        """
        Preveja a variação percentual do preço com base no sentimento.
        
        :param sentimento: valor numérico do sentimento.
        :return: variação percentual prevista.
        """
        if not self.treinado:
            raise Exception("Modelo não treinado. Execute o método treinar() primeiro.")
        X_novo = np.array([[sentimento]])
        previsao = self.model.predict(X_novo)
        return previsao[0]

def mix_previsao(sentimento, predictor, limiar_alto=10, limiar_baixo=-10):
    """
    Combina a previsão heurística e a previsão baseada em ML para gerar uma previsão mista.
    
    Retorna um dicionário com as previsões:
      - 'heuristica': previsão pela abordagem heurística.
      - 'ml': previsão pela abordagem de ML (convertida para texto).
      - 'mista': previsão final combinada.
    """
    # Previsão pela abordagem heurística
    previsao_heuristica = prever_tendencia_heuristica(sentimento, limiar_alto, limiar_baixo)
    
    # Previsão via ML (convertendo a variação prevista para um resultado textual)
    try:
        previsao_variacao_ml = predictor.prever_variacao(sentimento)
        if previsao_variacao_ml > 0:
            previsao_ml = "Alta"
        elif previsao_variacao_ml < 0:
            previsao_ml = "Queda"
        else:
            previsao_ml = "Estável"
    except Exception as e:
        print("Erro na previsão ML:", e)
        previsao_ml = previsao_heuristica  # fallback para heurística
    
    # Combinação simples: se as previsões coincidirem, usamos essa previsão;
    # caso contrário, priorizamos a previsão ML se o modelo estiver treinado.
    if previsao_ml == previsao_heuristica:
        previsao_mista = previsao_ml
    else:
        if predictor.treinado:
            previsao_mista = previsao_ml
        else:
            previsao_mista = previsao_heuristica
    
    return {
        "heuristica": previsao_heuristica,
        "ml": previsao_ml,
        "mista": previsao_mista
    }

# Exemplo de teste (pode ser executado separadamente para verificar o funcionamento)
if __name__ == "__main__":
    # Suponha que o sentimento atual seja 7.5 (exemplo)
    sentimento_atual = 7.5
    
    # Previsão pela abordagem heurística
    pred_heur = prever_tendencia_heuristica(sentimento_atual)
    print("Previsão Heurística:", pred_heur)
    
    # Instanciar e treinar o modelo ML com dados fictícios (para demonstração)
    predictor = PricePredictor()
    historico_sentimentos = [5, -3, 8, 12, -10, 0, 3, -5, 15, -8]      # Exemplo de dados
    historico_variacoes = [2, -1, 3, 4, -3, 0, 1, -2, 5, -4]             # Exemplo de variações percentuais
    predictor.treinar(historico_sentimentos, historico_variacoes)
    
    # Previsão via ML
    try:
        variacao_ml = predictor.prever_variacao(sentimento_atual)
        if variacao_ml > 0:
            pred_ml = "Alta"
        elif variacao_ml < 0:
            pred_ml = "Queda"
        else:
            pred_ml = "Estável"
    except Exception as e:
        pred_ml = pred_heur
    print("Previsão ML:", pred_ml)
    
    # Previsão mista (combinação das duas abordagens)
    previsoes = mix_previsao(sentimento_atual, predictor)
    print("Previsões Combinadas:", previsoes)
# EXEMPLO DE POLIMORFISMO:
# Resposta 1c: Foi criado uma segunda classe que herda de PricePredictor,
# mas SOBRESCREVE (override) o método 'prever_variacao'
# para ter uma lógica diferente.
class PricePredictorAvancado(PricePredictor):
    def prever_variacao(self, net_sentiment):
        """
        Usamos outra forma de cálculo:
        Ex.: net_sentiment * 0.5 (em vez de 0.25)
        """
        return net_sentiment * 0.5