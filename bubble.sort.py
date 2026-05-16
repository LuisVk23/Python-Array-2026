# Método Bubble Sort
def bubbleSort(array):

    # Percorre todo o array
    for i in range(len(array)):

        # Compara os elementos lado a lado
        for j in range(0, len(array) - i - 1):

            # Verifica se o elemento atual é maior que o próximo
            if array[j] > array[j + 1]:

                # Troca os valores de posição
                temp = array[j]
                array[j] = array[j + 1]
                array[j + 1] = temp


# Array com 15 números
numeros = [45, 12, 78, 3, 56, 89, 1, 34, 67, 23, 90, 11, 5, 72, 40]

print("Array original:")
print(numeros)

# Aplicando o Bubble Sort
bubbleSort(numeros)

print("\nArray ordenado em ordem crescente:")
print(numeros)