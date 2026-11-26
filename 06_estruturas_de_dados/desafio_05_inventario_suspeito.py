"""
DESAFIO 05: O INVENTÁRIO SUSPEITO DO LABORATÓRIO
Disciplina: Lógica de Programação com Python

RELATÓRIO DA INVESTIGAÇÃO:
Elimine duplicatas usando conjuntos (set) e previna o erro KeyError em dicionários
usando o método .get().

SUA MISSÃO:
1. Obtenha a lista de itens únicos a partir de uma lista com duplicatas.
2. Consulte chaves no dicionário de forma segura sem quebrar o programa.
"""

# TODO: Desenvolva o algoritmo abaixo:

itens = ["Microscópio", "Proveta", "Béquer", "Proveta", "Pipeta"]

itens_unicos = set(itens)

print("Itens únicos:", itens_unicos)

estoque = {
    "Microscópio": 10,
    "Proveta": 5,
    "Béquer": 8
}

print("Microscópio:",
estoque.get("Microscópio", 0))
print("Pipeta:", estoque.get("Pipeta", 0))