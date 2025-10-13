import requests

cep = input("Digite o CEP: ")
resposta = requests.get(f"https://viacep.com.br/ws/{cep}/json/")
dados = resposta.json()

print(f"Cidade: {dados['localidade']}")
print(f"UF: {dados['uf']}")
print(f"Bairro: {dados['bairro']}")
