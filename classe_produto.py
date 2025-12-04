from Produtos import Produto

def cadastrar():
    nome = input("Digite o Nome: ")
    codproduto = input("Digite o código do produto:")
    descricao = input("Digite a descrição do produto: ")
    tamanho = input("Digite o tamanho do produto")
    preco = float(input("Digite o preço do produto"))

    produto = Produto(codproduto, nome, descricao, tamanho, preco)


    produto.desconto()

resp = "s"

while resp == "s":
    cadastrar()
    resp = input("Deseja continuar?")
