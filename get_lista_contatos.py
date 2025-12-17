def get_lista_contatos(contatos):
    if not contatos:
        print("Nenhum contato na lista.")
    else:
        for i, contato in enumerate(contatos):
            print(f"{i + 1}. {contato['nome']} - {contato['telefone']} - {contato['email']} - {'Favorito' if contato['favorito'] else 'Não favorito'}")
    return contatos
