def get_lista_contatos_favoritos(contatos):
    contatos_favoritos = []
    for contato in contatos:
        if contato.get('favorito') == True:
            contatos_favoritos.append(contato)
    return contatos_favoritos
