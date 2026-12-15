import random

participantes = []

print("=== Cadastro de Rifas da Formatura ===")
print("Digite 'fim' para encerrar o cadastro e realizar o sorteio.\n")

while True:
    nome = input("Nome do comprador: ").strip()

    if nome.lower() == "fim":
        break

    if nome:
        participantes.append(nome)
    else:
        print("Nome vazio não registado. Tente novamente.")

if participantes:
    vencedor = random.choice(participantes)
    print("\n--- Resultado do Sorteio ---")
    print(f"Total de rifas registadas: {len(participantes)}")
    print(f"Ganhador(a) do prémio: {vencedor}")
else:
    print("\nNenhuma rifa foi registada. Não foi possível realizar o sorteio.")
