# Abrindo arquivo texto

arquivo = open("texto.txt", "r", encoding="utf-8")

# Lendo tudo
conteudo = arquivo.read()
print("CONTEÚDO COMPLETO:\n", conteudo)

# Voltando para o início do arquivo
arquivo.seek(0)

# Lendo primeira linha
primeira_linha = arquivo.readline()
print("\nPRIMEIRA LINHA:\n", primeira_linha)

# Voltando novamente
arquivo.seek(0)

# Lendo tudo em lista de linhas
linhas = arquivo.readlines()
print("\nTODAS AS LINHAS:")
print(linhas)

# Fechando arquivo
arquivo.close()


# Versão com WITH (mais correta)
print("\nUSANDO WITH:")

with open("texto.txt", "r", encoding="utf-8") as arq:
    print(arq.read())