def selectionSort(array):

    for i in range(len(array)):

        menor = i

        for j in range(i + 1, len(array)):

            if array[j] < array[menor]:
                menor = j

        temp = array[i]
        array[i] = array[menor]
        array[menor] = temp

    return array


numeros = [45, 12, 78, 3, 56, 89, 21, 34, 90, 11, 67, 5, 28, 49, 10]

print("Original:", numeros)

ordenado = selectionSort(numeros)

print("Ordenado:", ordenado)