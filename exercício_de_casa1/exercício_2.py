def ordenar_lista(numeros):
    lista = numeros.copy()  # Evita alterar a lista original por acidente
    tamanho = len(lista)

    for i in range(tamanho):
        for j in range(0, tamanho - 1 - i):
            if lista[j] > lista[j + 1]:
                lista[j], lista[j + 1] = lista[j + 1], lista[j]

    return lista


# Exemplo de uso
valores = [5, 2, 9, 1, 5, 3]
print("Original:", valores)
print("Ordenada:", ordenar_lista(valores))
