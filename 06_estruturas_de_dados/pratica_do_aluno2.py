matriz = [
    [1, 2],
    [3, 4]
]

soma = 0

for linha in matriz:
    for elemento in linha:
        soma += elemento

print("A soma dos elementos é:", soma)