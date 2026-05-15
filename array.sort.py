# Microatividade 1 - Ordenação com sort()

# Array de números (15 valores aleatórios)
numeros = [45, 12, 78, 3, 56, 89, 21, 34, 90, 11, 67, 5, 28, 49, 10]

print("Original:", numeros)

# Ordenação crescente
numeros.sort()
print("Crescente:", numeros)

# Ordenação decrescente
numeros.sort(reverse=True)
print("Decrescente:", numeros)


# Array de strings
dados = ["nome", "dataNascimento", "cpf", "rg"]

print("\nOriginal:", dados)

# Ordem alfabética crescente
dados.sort()
print("Crescente:", dados)

# Ordem alfabética decrescente
dados.sort(reverse=True)
print("Decrescente:", dados)