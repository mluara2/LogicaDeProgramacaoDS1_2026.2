carrinho_compras = []

for i in range(3):
    produto = input("Digite um produto: ")
    carrinho_compras.append(produto)

carrinho_compras.sort()

print(carrinho_compras)