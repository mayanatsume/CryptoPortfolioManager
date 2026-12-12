class Criptomoeda:
    def __init__(self, nome, quantidade, preco_compra, preco_atual=0):
        self.nome = nome
        self.quantidade = quantidade
        self.preco_compra = preco_compra
        self.preco_atual = preco_atual

    def calcular_valor_total(self):
        return self.quantidade * self.preco_atual

    def calcular_variacao_percentual(self):
        if self.preco_compra > 0:
            return ((self.preco_atual - self.preco_compra) / self.preco_compra) * 100
        return 0
