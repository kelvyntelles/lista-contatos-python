from adicionar_contato import adicionar_contato
from get_lista_contatos import get_lista_contatos
from editar_contato import editar_contato
from favoritar_ou_desfavoritar_contato import favoritar_ou_desfavoritar_contato
from get_lista_contatos_favoritos import get_lista_contatos_favoritos
from deletar_contato import deletar_contato

print("O que deseja fazer no aplicativo?")
print("1 - Adicionar novo contato")
print("2 - Ver lista de contatos")
print("3 - Editar contato")
print("4 - Marcar/desmarcar contato como favorito")
print("5 - Ver lista de contatos favoritos")
print("6 - Apagar contato")
print("7 - Sair do aplicativo")

contatos = []

opcao = input("Digite o número da opção desejada: ")

while True:
    if opcao == "1":
        nome = input("Digite o nome do contato: ")
        telefone = input("Digite o telefone do contato: ")
        email = input("Digite o email do contato: ")

        try:
            adicionar_contato(contatos, nome, telefone, email)
        except Exception as e:
            print(f"Erro ao adicionar contato: {e}")

        print("Contato adicionado com sucesso!")
        opcao = input("\nDigite o número da opção desejada: ")
    elif opcao == "2":
        get_lista_contatos(contatos)
        opcao = input("\nDigite o número da opção desejada: ")
    elif opcao == "3":
        indice = int(input("Digite o índice do contato que deseja editar (começando de 1): ")) - 1
        if indice < 0 or indice >= len(contatos):
            print("Índice de contato inválido.")
            opcao = input("\nDigite o número da opção desejada: ")
            continue
        novo_nome = input("Digite o novo nome do contato (ou deixe em branco para não alterar): ")
        novo_telefone = input("Digite o novo telefone do contato (ou deixe em branco para não alterar): ")
        novo_email = input("Digite o novo email do contato (ou deixe em branco para não alterar): ")
        try:
            editar_contato(contatos, indice, novo_nome or None, novo_telefone or None, novo_email or None)
            print("Contato editado com sucesso!")
        except IndexError as e:
            print(f"Erro ao editar contato: {e}")
        opcao = input("\nDigite o número da opção desejada: ")
    elif opcao == "4":
        indice = int(input("Digite o índice do contato que deseja favoritar/desfavoritar (começando de 1): ")) - 1
        try:
            favoritar_ou_desfavoritar_contato(contatos, indice)
        except Exception as e:
            print(f"Erro ao favoritar/desfavoritar contato: {e}")
        opcao = input("\nDigite o número da opção desejada: ")
    elif opcao == "5":
        contatos_favoritos = get_lista_contatos_favoritos(contatos)
        if not contatos_favoritos:
            print("Nenhum contato favorito encontrado.")
        else:
            print("Lista de Contatos Favoritos:")
            for i, contato in enumerate(contatos_favoritos, start=1):
                print(f"{i}. Nome: {contato['nome']}, Telefone: {contato['telefone']}, Email: {contato['email']}")
        opcao = input("\nDigite o número da opção desejada: ")
    elif opcao == "6":
        indice = int(input("Digite o índice do contato que deseja apagar (começando de 1): ")) - 1
        try:
            deletar_contato(contatos, indice)
            print("Contato apagado com sucesso!")
        except IndexError as e:
            print(f"Erro ao apagar contato: {e}")
        opcao = input("\nDigite o número da opção desejada: ")
    else:
        print("Aplicativo encerrado.")
        break
