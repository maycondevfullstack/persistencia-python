import time

# =========================
# BUBBLE SORT
# =========================
def bubble_sort(lista):
    array = lista.copy()

    for i in range(len(array)):
        for j in range(0, len(array) - i - 1):
            if array[j] > array[j + 1]:
                array[j], array[j + 1] = array[j + 1], array[j]

    return array


# =========================
# SELECTION SORT
# =========================
def selection_sort(lista):
    array = lista.copy()

    for i in range(len(array)):
        menor = i

        for j in range(i + 1, len(array)):
            if array[j] < array[menor]:
                menor = j

        array[i], array[menor] = array[menor], array[i]

    return array


# =========================
# LER ARQUIVO E PEGAR PALAVRAS
# =========================
palavras = []

with open("texto.txt", "r", encoding="utf-8") as arq:
    for linha in arq:
        linha = linha.replace(".", "").replace(",", "")
        palavras.extend(linha.split())


# =========================
# SORT NATIVO
# =========================
lista_sort = palavras.copy()

inicio = time.time()
lista_sort.sort()
fim = time.time()

print("\nSORT NATIVO:")
print(lista_sort)
print("Tempo:", fim - inicio)


# =========================
# BUBBLE SORT
# =========================
inicio = time.time()
bubble = bubble_sort(palavras)
fim = time.time()

print("\nBUBBLE SORT:")
print(bubble)
print("Tempo:", fim - inicio)


# =========================
# SELECTION SORT
# =========================
inicio = time.time()
selection = selection_sort(palavras)
fim = time.time()

print("\nSELECTION SORT:")
print(selection)
print("Tempo:", fim - inicio)


# =========================
# SALVAR RESULTADO EM ARQUIVO
# =========================
with open("palavras_ordenadas.txt", "w", encoding="utf-8") as arq:
    for palavra in lista_sort:
        arq.write(palavra + "\n")

print("\nArquivo palavras_ordenadas.txt criado!")