import random

def logic_cadastrar_jogo(db, nome, genero, plataforma):#Função 1
    #Cadastra um JOGO no CATÁLOGO.
    if nome in db["jogos"]:
        return (False, "Jogo já existe no catálogo.")
    db["jogos"][nome] = {
        "nome": nome, # Adicionado para facilitar a listagem
        "genero": genero,
        "plataforma": plataforma,
        "avaliacoes": []
    }
    return (True, "Jogo cadastrado no catálogo.")

def logic_listar_todos_os_jogos(db):#Função 2
    #Lista todos os JOGOS do CATÁLOGO.
    return list(db["jogos"].values())

def logic_editar_informacoes_jogo(db, nome_original, novo_genero, nova_plataforma):#Função 3
    #Edita as informações de um JOGO no CATÁLOGO.
    if nome_original not in db["jogos"]:
        return (False, "Jogo não encontrado no catálogo.")
    db["jogos"][nome_original]["genero"] = novo_genero
    db["jogos"][nome_original]["plataforma"] = nova_plataforma
    return (True, "Jogo atualizado no catálogo.")


def logic_cadastrar_jogador(db, nome_jogador):#Função 4
    #Cadastra um JOGADOR.
    if nome_jogador in db["jogadores"]:
        return (False, "Jogador já existe.")
    db["jogadores"][nome_jogador] = {"info": "Jogador ativo"}
    return (True, "Jogador cadastrado.")

def logic_listar_jogadores(db):#Função 5
    #Lista todos os JOGADORES.
    return list(db["jogadores"].keys())

def logic_registrar_partida(db, nome_jogador, nome_jogo, pontos):#Função 6
    #Registra uma PARTIDA jogada por um JOGADOR em um JOGO.
    if nome_jogador not in db["jogadores"]:
        return (False, "Jogador não encontrado.")
    if nome_jogo not in db["jogos"]:
        return (False, "Jogo não encontrado no catálogo.")
        
    partida = {"jogador": nome_jogador, "jogo": nome_jogo, "pontos": pontos}
    db["partidas"].append(partida)
    return (True, "Partida registrada.")

def logic_exibir_historico_partidas(db, nome_jogador):#Função 7
    #Exibe o HISTÓRICO de PARTIDAS de um JOGADOR.
    if nome_jogador not in db["jogadores"]:
        return [] # Retorna lista vazia se jogador não existe
    
    historico = [p for p in db["partidas"] if p["jogador"] == nome_jogador]
    return historico

def logic_avaliar_jogo(db, nome_jogo, nota):#Função 8
    #Avalia um JOGO no CATÁLOGO.
    if nome_jogo not in db["jogos"]:
        return (False, "Jogo não encontrado no catálogo.")
    if not (1 <= nota <= 5):
        return (False, "Nota deve ser entre 1 e 5.")
        
    db["jogos"][nome_jogo]["avaliacoes"].append(nota)
    return (True, "Avaliação registrada.")

def logic_calcular_media_avaliacoes(db, nome_jogo):#Função 9
    #Calcula a MÉDIA das AVALIAÇÕES 
    if nome_jogo not in db["jogos"]:
        return None  # Jogo não existe
        
    avaliacoes = db["jogos"][nome_jogo]["avaliacoes"]
    if not avaliacoes:
        return 0.0  # Média 0
        
    media = sum(avaliacoes) / len(avaliacoes)
    return media

def logic_buscar_jogo(db, tipo, termo):#Função 10
    #Busca JOGOS no CATÁLOGO por NOME ou GÊNERO.
    resultados = []
    termo = termo.lower()
    for nome, dados in db["jogos"].items():
        if tipo == 'nome':
            if termo in nome.lower():
                resultados.append(dados)
        elif tipo == 'genero':
            if termo == dados["genero"].lower():
                resultados.append(dados)
    return resultados

def logic_filtrar_jogos_por_plataforma(db, plataforma):#Função 11
    #Filtra JOGOS no CATÁLOGO por PLATAFORMA.
    resultados = []
    plataforma = plataforma.lower()
    for dados in db["jogos"].values():
        if plataforma in dados["plataforma"].lower():
            resultados.append(dados)
    return resultados

def logic_excluir_jogo(db, nome):#Função 12
    #Exclui um JOGO do CATÁLOGO.
    if nome not in db["jogos"]:
        return (False, "Jogo não encontrado no catálogo.")
    del db["jogos"][nome]
    return (True, "Jogo excluído do catálogo.")