import logic

def before_scenario(context, scenario):
    #para rodar antes do cenario, cria um db vazio
    context.db = {
        "jogos": {},
        "jogadores": {},
        "partidas": []
    }