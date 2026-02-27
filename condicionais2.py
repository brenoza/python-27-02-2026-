nome = input("Digite seu nome:")
if len(nome) > 5:
    print("Seu nome é grande, ele possui mais")
print(f"Ele possui {len(nome)} caracteres.")

valor = int(input("Digite um numero:"))
if valor % 2 == 0:
    print("O numero é par")
else:
    print("O numero é ímpar")

nota = float(input("Digite sua nota"))

if nota >= 10:
    print("Passou")
else:
    if nota == 7:
        print("Pode melhorar")
    else:
        print("Recuperação")

idade = int(input("Digite a idade:"))
    print("Faixa permitida")
else:
    print("Fora da faixa")
