opcao = int(input("Digite a opção desejada (1, 2 ou 3): "))
match opcao:
    case 1:
        print("Consultar livro")
    case 2:
        print("Realizar empréstimo")
    case 3:
        print("Devolver o livro")
    case _:
        print("Opção não encontrada")