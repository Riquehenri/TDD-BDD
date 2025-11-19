import pytest
import logic  

#Prepara os testes

@pytest.fixture
def db_vazio():
    #retorma um DB vazio
    return {"jogos": {}, "jogadores": {}, "partidas": []}

@pytest.fixture
def db_com_dados(db_vazio):
    #retorna um DB com alguns dados pré-cadastrados
    logic.logic_cadastrar_jogo(db_vazio, "The Witcher 3", "RPG", "PC")
    logic.logic_cadastrar_jogo(db_vazio, "Stardew Valley", "Simulação", "PC/Mobile")
    logic.logic_cadastrar_jogador(db_vazio, "Alice")
    return db_vazio

#TDD 12 FUNÇOES

def test_cadastrar_jogo_sucesso(db_vazio):#Função 1
    success, msg = logic.logic_cadastrar_jogo(db_vazio, "Cyberpunk 2077", "RPG", "PC")
    assert success is True
    assert "Cyberpunk 2077" in db_vazio["jogos"]

def test_listar_todos_os_jogos(db_com_dados):#Função 2
    jogos = logic.logic_listar_todos_os_jogos(db_com_dados)
    assert len(jogos) == 2

def test_editar_informacoes_jogo(db_com_dados):#Função 3
    logic.logic_editar_informacoes_jogo(db_com_dados, "The Witcher 3", "RPG de Ação", "PC/PS4")
    jogo = db_com_dados["jogos"]["The Witcher 3"]
    assert jogo["genero"] == "RPG de Ação"

def test_cadastrar_jogador_sucesso(db_vazio):#Função 4
    success, msg = logic.logic_cadastrar_jogador(db_vazio, "Bob")
    assert success is True
    assert "Bob" in db_vazio["jogadores"]

def test_listar_jogadores(db_com_dados):#Função 5
    jogadores = logic.logic_listar_jogadores(db_com_dados)
    assert len(jogadores) == 1
    assert "Alice" in jogadores

def test_registrar_partida_sucesso(db_com_dados):#Função 6
    success, msg = logic.logic_registrar_partida(db_com_dados, "Alice", "The Witcher 3", 150)
    assert success is True
    assert len(db_com_dados["partidas"]) == 1

def test_exibir_historico_partidas(db_com_dados):#Função 7
    logic.logic_registrar_partida(db_com_dados, "Alice", "The Witcher 3", 100)
    historico = logic.logic_exibir_historico_partidas(db_com_dados, "Alice")
    assert len(historico) == 1

def test_avaliar_jogo(db_com_dados):#Função 8
    logic.logic_avaliar_jogo(db_com_dados, "The Witcher 3", 5)
    assert db_com_dados["jogos"]["The Witcher 3"]["avaliacoes"] == [5]

def test_calcular_media_avaliacoes(db_com_dados):#Função 9
    logic.logic_avaliar_jogo(db_com_dados, "The Witcher 3", 5)
    logic.logic_avaliar_jogo(db_com_dados, "The Witcher 3", 3)
    media = logic.logic_calcular_media_avaliacoes(db_com_dados, "The Witcher 3")
    assert media == 4.0

def test_buscar_jogo_por_nome(db_com_dados):#Função 10
    resultados = logic.logic_buscar_jogo(db_com_dados, "nome", "Witcher")
    assert len(resultados) == 1
    assert resultados[0]["genero"] == "RPG"

def test_filtrar_jogos_por_plataforma(db_com_dados):#Função 11
    resultados = logic.logic_filtrar_jogos_por_plataforma(db_com_dados, "Mobile")
    assert len(resultados) == 1
    assert resultados[0]["genero"] == "Simulação"


def test_excluir_jogo(db_com_dados):#Função 12
    logic.logic_excluir_jogo(db_com_dados, "The Witcher 3")
    assert "The Witcher 3" not in db_com_dados["jogos"]
    assert len(db_com_dados["jogos"]) == 1