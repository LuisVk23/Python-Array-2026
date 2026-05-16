# Abrindo o arquivo txt
arquivo = open("loremipsum.txt", "r", encoding="utf-8")

# Lendo todo o conteúdo do arquivo
conteudo = arquivo.read()

print("Conteúdo completo do arquivo:\n")
print(conteudo)

# Fecha o arquivo
arquivo.close()

# Abrindo novamente para ler a primeira linha
arquivo = open("loremipsum.txt", "r", encoding="utf-8")

print("\nPrimeira linha do arquivo:\n")
print(arquivo.readline())

# Volta o cursor para o início do arquivo
arquivo.seek(0)

# Lendo os 3 primeiros caracteres
print("Primeiros 3 caracteres do arquivo:\n")
print(arquivo.read(3))

arquivo.close()

# Utilizando WITH
print("\nLeitura utilizando WITH:\n")

with open("loremipsum.txt", "r", encoding="utf-8") as arquivo:
    conteudo_with = arquivo.read()
    print(conteudo_with)