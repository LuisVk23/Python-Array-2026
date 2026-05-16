# Array de números inteiros aleatórios
numeros = [45, 12, 78, 3, 56, 89, 1, 34, 67, 23, 90, 11, 5, 72, 40]

print("Array original:")
print(numeros)

# Ordenação crescente
numeros.sort()

print("\nArray em ordem crescente:")
print(numeros)

# Ordenação decrescente
numeros.sort(key=None, reverse=True)

print("\nArray em ordem decrescente:")
print(numeros)

# Array de strings
nomes = [
    "Carlos",
    "Ana",
    "Bruno",
    "Fernanda",
    "Lucas",
    "Mariana",
    "João",
    "Patricia"
]

print("\nArray de strings original:")
print(nomes)

# Ordenação crescente
nomes.sort()

print("\nStrings em ordem alfabética crescente:")
print(nomes)

# Ordenação decrescente
nomes.sort(key=None, reverse=True)

print("\nStrings em ordem alfabética decrescente:")
print(nomes)

# Dados extras solicitados
nome = "Luiss Viktor"
dataNascimento = "01/01/2000"
cpf = "000.000.000-00"
rg = "00.000.000-0"

print("\nDados pessoais:")
print("Nome:", nome)
print("Data de Nascimento:", dataNascimento)
print("CPF:", cpf)
print("RG:", rg)