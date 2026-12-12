class Portfolio:
    def __init__(self):
        self.moedas = []  # Lista para armazenar informações das moedas

    def adicionar_moeda(self, nome, quantidade, preco_compra, preco_atual):
        """
        Adiciona uma moeda ao portfólio.
        """
        self.moedas.append({
            "nome": nome,
            "quantidade": quantidade,
            "preco_compra": preco_compra,
            "preco_atual": preco_atual
        })

    def listar_moedas(self):
        """
        Retorna a lista de moedas no portfólio.
        """
        return self.moedas

    def calcular_total_investido(self):
        """
        Calcula o valor total investido (soma de quantidade * preço de compra).
        """
        total = sum(moeda["quantidade"] * moeda["preco_compra"] for moeda in self.moedas)
        return total

    def calcular_lucro_total(self):
        """
        Calcula o lucro total atual (baseado no preço atual e preço de compra).
        """
        lucro = sum(
            (moeda["preco_atual"] - moeda["preco_compra"]) * moeda["quantidade"] for moeda in self.moedas
        )
        return lucro

    def calcular_lucro_prejuizo(self):
        """
        Calcula a proporção de lucro e prejuízo no portfólio.
        Retorna uma tupla com (lucro_total, prejuizo_total).
        """
        lucro = 0
        prejuizo = 0

        for moeda in self.moedas:
            diferenca = (moeda["preco_atual"] - moeda["preco_compra"]) * moeda["quantidade"]
            if diferenca > 0:
                lucro += diferenca
            else:
                prejuizo += abs(diferenca)  # Prejuízo sempre positivo

        return lucro, prejuizo

