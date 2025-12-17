def deletar_contato(contatos, indice):
    if indice < 0 or indice >= len(contatos):
        raise IndexError("Índice do contato inválido.")
    del contatos[indice]
