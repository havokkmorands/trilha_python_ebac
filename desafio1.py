nome = input("Digite seu nome: ")
idade = int(input("Digite sua idade: "))

if idade >= 18:
    print(f"Bem-vindo(a) ao evento, {nome}!")
else:
    print("Volte quando for maior de idade!")