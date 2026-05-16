array = [45, 12, 78, 3, 56, 89, 1, 34, 67, 23, 90, 11, 5, 72, 40]

print("Array original:")
print(array)

# Algoritmo Selection Sort
for i in range(len(array)):

    # Variável recebe a posição atual
    menor = i

    # Procura o menor elemento no restante do array
    for j in range(i + 1, len(array)):

        # Verifica se existe valor menor
        if array[menor] > array[j]:
            menor = j

    # Troca os valores de posição
    temp = array[i]
    array[i] = array[menor]
    array[menor] = temp

# Exibe o array ordenado
print("\nArray ordenado em ordem crescente:")
print(array)