from Pessoa1 import Pessoa

def cadastrar():
    nome = input("Digite o Nome: ")
    dnasc = input("Digite data de nascimento:")
    sexo = input("Digite Sexo: ")
    pessoa = Pessoa(nome, dnasc, sexo)
    print("Nome:", pessoa.nome, "Data de nascimento:", pessoa.data_nascimento)

resp = "s"

while resp=="s":
    cadastrar()
    resp = input("Deseja continuar?")