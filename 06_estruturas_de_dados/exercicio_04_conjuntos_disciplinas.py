"""
EXERCÍCIO 04: Conjuntos (Set) de Disciplinas
Disciplina: Lógica de Programação com Python

ENUNCIADO:
Crie 2 sets de estudantes (alunos_web e alunos_banco).
Calcule e imprima a Interseção (&) e a Diferença (-).
"""

# TODO: Desenvolva o algoritmo abaixo:

alunos_web = {"Ryan", "João", "Maria", "Pedro"}
alunos_banco = {"Ryan", "Maria", "Ana", "Carlos"}

print("Interseção:", alunos_web & alunos_banco)

print("Diferença:", alunos_web - alunos_banco)
