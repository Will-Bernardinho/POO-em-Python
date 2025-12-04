class Produto:
    def __init__(self, codproduto, nome, descricao, tamanho, preco):
        self.codproduto = codproduto
        self.nome = nome
        self.descricao = descricao
        self.tamanho = tamanho
        self.preco = preco

    def desconto(self):
        desc = self.preco*10/100
        valdesc = self.preco-desc
        print(f"O produto {self.nome}, tem o preço{self.preco}, receberá o desconto de {desc}, e terá seu valor final de{valdesc}")