"""
EXERCÍCIO 03: Dicionário da Equipe EcoRadar
Disciplina: Lógica de Programação com Python

ENUNCIADO:
Estruture um dicionário com 3 membros (matrícula -> cargo).
Leia uma matrícula via terminal e exiba a função correspondente cadastrada.
"""

# TODO: Desenvolva o algoritmo abaixo:

equipe = {
    101: "Programador",
    102: "Analista",
    103: "Designer"
}

matricula = int(input("Digite a matrícula: "))

if matricula in equipe:
    print("Cargo:", equipe[matricula])
else:
    print("Matrícula não encontrada. ")