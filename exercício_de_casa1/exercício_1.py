def fatorial(n):
    resultado = 1
    for i in range(1, n + 1):
        resultado = resultado * i
    return resultado


while True:
    numero = int(input("Digite um número (0 para sair): "))

    if numero == 0:
        print("Programa encerrado.")
        break

    if numero < 0:
        print("Digite apenas números inteiros positivos.")
        continue

    print(f"Fatorial de {numero} = {fatorial(numero)}")
