def favoritar_ou_desfavoritar_contato(contatos, indice):
    if indice >= 0 and indice < len(contatos):
        contatos[indice]['favorito'] = not contatos[indice]['favorito']
        status = "favoritado" if contatos[indice]['favorito'] else "desfavoritado"
        print(f"Contato {contatos[indice]['nome']} foi {status}.")
    else:
        print("Índice inválido.")
    return contatos
