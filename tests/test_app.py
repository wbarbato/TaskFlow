def tarefa_ja_existe(lista_tarefas, novo_titulo):

    return novo_titulo in lista_tarefas


def test_validacao_tarefa_duplicada():

    tarefas = [
        "Estudar Python",
        "Fazer Trabalho ADS"
    ]

    assert tarefa_ja_existe(
        tarefas,
        "Estudar Python"
    ) == True