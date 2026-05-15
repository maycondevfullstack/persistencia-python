# Criando arquivo e escrevendo conteúdo

texto = list()

texto.append("Primeira linha escrita pelo Python")
texto.append("Segunda linha adicionada na lista")
texto.append("Terceira linha de teste")
texto.append("Persistência de dados com Python")

with open("saida.txt", "w", encoding="utf-8") as arquivo:
    for linha in texto:
        arquivo.write(linha + "\n")

print("Arquivo criado com sucesso!")