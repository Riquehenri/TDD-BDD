from behave import *
import logic

# Passos Given

@given('o banco de dados está inicializado')
def step_impl(context):
    #Parte do environment.py que inicializa o DB
    pass

@given('existe um jogo "{nome}" com gênero "{genero}" e plataforma "{plataforma}"')
def step_impl(context, nome, genero, plataforma):
    logic.logic_cadastrar_jogo(context.db, nome, genero, plataforma)

@given('existe o jogador "{nome}"')
def step_impl(context, nome):
    logic.logic_cadastrar_jogador(context.db, nome)

@given('"{jogador}" registrou uma partida de "{jogo}" com {pontos:d} pontos')
def step_impl(context, jogador, jogo, pontos):
    logic.logic_registrar_partida(context.db, jogador, jogo, pontos)

@given('"{jogador}" avaliou "{jogo}" com nota {nota:d}')
def step_impl(context, jogador, jogo, nota):
    logic.logic_avaliar_jogo(context.db, jogo, nota)


# Passos when

@when('eu cadastro um novo jogo com nome "{nome}", gênero "{genero}" e plataforma "{plataforma}"')
def step_impl(context, nome, genero, plataforma):
    logic.logic_cadastrar_jogo(context.db, nome, genero, plataforma)

@when('eu solicito a lista de todos os jogos')
def step_impl(context):
    context.resultado_lista = logic.logic_listar_todos_os_jogos(context.db)

@when('eu edito o jogo "{nome}" para ter o gênero "{genero}" e plataforma "{plataforma}"')
def step_impl(context, nome, genero, plataforma):
    logic.logic_editar_informacoes_jogo(context.db, nome, genero, plataforma)

@when('eu excluo o jogo "{nome}"')
def step_impl(context):
    logic.logic_excluir_jogo(context.db, nome)

@when('eu busco pelo nome "{termo}"')
def step_impl(context, termo):
    context.resultado_busca = logic.logic_buscar_jogo(context.db, 'nome', termo)

@when('eu busco pelo gênero "{termo}"')
def step_impl(context, termo):
    context.resultado_busca = logic.logic_buscar_jogo(context.db, 'genero', termo)
    
@when('eu filtro pela plataforma "{termo}"')
def step_impl(context, termo):
    context.resultado_busca = logic.logic_filtrar_jogos_por_plataforma(context.db, termo)

@when('eu peço o histórico de partidas de "{jogador}"')
def step_impl(context, jogador):
    context.resultado_lista = logic.logic_exibir_historico_partidas(context.db, jogador)

@when('eu calculo a média de avaliações de "{jogo}"')
def step_impl(context, jogo):
    context.media_calculada = logic.logic_calcular_media_avaliacoes(context.db, jogo)


# Passos then

@then('o jogo "{nome}" deve existir no catálogo')
def step_impl(context, nome):
    assert nome in context.db["jogos"]

@then('o jogo "{nome}" não deve mais existir no catálogo')
def step_impl(context, nome):
    assert nome not in context.db["jogos"]

@then('eu devo ver "{nome}"')
def step_impl(context, nome):
    # Verifica se algum item na lista de resultado tem o nome esperado
    encontrado = any(item.get('nome') == nome for item in context.resultado_lista)
    assert encontrado, f"O jogo '{nome}' não foi encontrado na lista"

@then('eu devo encontrar "{nome}"')
def step_impl(context, nome):
    # Verifica se algum item na lista de resultado tem o nome esperado
    encontrado = any(item.get('nome') == nome for item in context.resultado_busca)
    assert encontrado, f"O jogo '{nome}' não foi encontrado nos resultados da busca"

@then('eu não devo encontrar "{nome}"')
def step_impl(context, nome):
    encontrado = any(item.get('nome') == nome for item in context.resultado_busca)
    assert not encontrado, f"O jogo '{nome}' foi encontrado indevidamente"

@then('o jogo "{nome}" deve ter o gênero "{genero}"')
def step_impl(context, nome, genero):
    assert context.db["jogos"][nome]["genero"] == genero

@then('a média deve ser {media:f}')
def step_impl(context, media):
    assert context.media_calculada == media, f"Esperado {media}, mas foi {context.media_calculada}"