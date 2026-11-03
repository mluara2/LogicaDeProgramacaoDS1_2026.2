"""
EXERCÍCIO 02: Modularizando Relatório de Viagem
Disciplina: Lógica de Programação com Python

ENUNCIADO:
Crie duas funções:
1. `calcular_custo_transporte(distancia_km, consumo_kml, preco_combustivel)`
2. `calcular_custo_alimentacao(qtd_pessoas, dias, diaria_alimentacao)`

No programa principal, leia os dados, execute as funções e mostre o custo total da viagem.
"""

# TODO: Desenvolva as funções e o programa principal abaixo:

def calcular_custo_transporte(distancia_km, consumo_km_l, preco_combustivel):
    return (distancia_km / consumo_km_l) * preco_combustivel

def calcular_custo_alimentacao(qtd_pessoas, dias, diaria_alimentacao):
    return qtd_pessoas * dias * diaria_alimentacao

# Teste
custo_transporte = calcular_custo_transporte(500, 10, 5.50)
custo_alimentacao = calcular_custo_alimentacao(3, 4, 50.00)
custo_total = custo_transporte + custo_alimentacao

print(f"Custo de transporte: R$ {custo_transporte:.2f}")
print(f"Custo de alimentação: R$ {custo_alimentacao:.2f}")
print(f"Custo total da viagem: R$ {custo_total:.2f}")
