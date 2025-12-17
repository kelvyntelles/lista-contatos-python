def editar_contato(contatos, indice, novo_nome=None, novo_telefone=None, novo_email=None):
    if indice < 0 or indice >= len(contatos):
        raise IndexError("Índice de contato inválido.")

    if novo_nome:
        contatos[indice]['nome'] = novo_nome
    if novo_telefone:
        contatos[indice]['telefone'] = novo_telefone
    if novo_email:
        contatos[indice]['email'] = novo_email

    return contatos
