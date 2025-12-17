def adicionar_contato(lista_contatos, nome, telefone, email):
    contato = {
        'nome': nome,
        'telefone': telefone,
        'email': email,
        'favorito': False
    }
    lista_contatos.append(contato)
