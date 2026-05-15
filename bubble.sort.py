def bubbleSort(array):

    for i in range(len(array)):

        for j in range(0, len(array) - i - 1):

            if array[j] > array[j + 1]:

                temp = array[j]
                array[j] = array[j + 1]
                array[j + 1] = temp

    return array


numeros = [45, 12, 78, 3, 56, 89, 21, 34, 90, 11, 67, 5, 28, 49, 10]

print("Original:", numeros)

ordenado = bubbleSort(numeros)

print("Ordenado:", ordenado)