import inquirer
import os
import time
from rich.console import Console
from rich.panel import Panel

# Importa nossos módulos
import logic
import database

console = Console()
db = {}  # Onde nosso banco de dados fica em memória
#Interface
def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')

def pausar(mensagem="Pressione Enter para continuar..."):
    try:
        input(mensagem)
    except KeyboardInterrupt:
        return

def exibir_titulo(texto):
    painel = Panel.fit(f"[bold cyan]{texto}[/bold cyan]")
    console.print(painel, justify="center")

def exibir_sucesso(mensagem):
    console.print(f"[bold green]✓ {mensagem}[/bold green]")
    database.salvar_banco_de_dados(db) # Salva no disco
    time.sleep(2)

def exibir_erro(mensagem):
    console.print(f"[bold red]! {mensagem}[/bold red]")
    time.sleep(2)

#12 funcionalidades 

def ui_cadastrar_jogo():
    limpar_tela()
    exibir_titulo("Catálogo: 1. Cadastrar Jogo")
    nome = inquirer.text(message="Nome do jogo:")
    genero = inquirer.text(message="Gênero:")
    plataforma = inquirer.text(message="Plataforma(s):")
    success, msg = logic.logic_cadastrar_jogo(db, nome, genero, plataforma)
    if success: exibir_sucesso(msg)
    else: exibir_erro(msg)

def ui_listar_jogos():
    limpar_tela()
    exibir_titulo("Catálogo: 2. Listar Todos os Jogos")
    jogos = logic.logic_listar_todos_os_jogos(db)
    if not jogos:
        exibir_erro("Nenhum jogo cadastrado no catálogo.")
        return
    for jogo in jogos:
        console.print(f"  - [cyan]{jogo['nome']}[/cyan] (Gênero: {jogo['genero']}, Plataforma: {jogo['plataforma']})")
    pausar()

def ui_editar_jogo():
    limpar_tela()
    exibir_titulo("Catálogo: 3. Editar Jogo")
    nomes_jogos = list(db["jogos"].keys())
    if not nomes_jogos:
        exibir_erro("Nenhum jogo para editar.")
        return
    escolha = inquirer.prompt([inquirer.List('jogo', message="Qual jogo editar?", choices=nomes_jogos)])
    if not escolha: return
    
    nome_original = escolha['jogo']
    jogo_atual = db["jogos"][nome_original]
    novo_genero = inquirer.text(message="Novo gênero:", default=jogo_atual["genero"])
    nova_plataforma = inquirer.text(message="Nova plataforma:", default=jogo_atual["plataforma"])
    
    success, msg = logic.logic_editar_informacoes_jogo(db, nome_original, novo_genero, nova_plataforma)
    if success: exibir_sucesso(msg)
    else: exibir_erro(msg)

def ui_excluir_jogo():
    limpar_tela()
    exibir_titulo("Catálogo: 4. Excluir Jogo")
    nomes_jogos = list(db["jogos"].keys())
    if not nomes_jogos:
        exibir_erro("Nenhum jogo para excluir.")
        return
    perguntas = [
        inquirer.List('jogo', message="Qual jogo excluir?", choices=nomes_jogos),
        inquirer.Confirm('confirm', message="Tem certeza?", default=False)
    ]
    escolha = inquirer.prompt(perguntas)
    if escolha and escolha['confirm']:
        success, msg = logic.logic_excluir_jogo(db, escolha['jogo'])
        if success: exibir_sucesso(msg)
        else: exibir_erro(msg)
    else:
        exibir_erro("Exclusão cancelada.")

def ui_buscar_filtrar_jogos():
    limpar_tela()
    exibir_titulo("Catálogo: 5/6. Buscar e Filtrar")
    tipo_busca = inquirer.prompt([inquirer.List('tipo', message="Buscar por:", choices=["Nome", "Gênero", "Plataforma"])])
    if not tipo_busca: return
    
    termo = inquirer.text(message="Digite o termo de busca:")
    resultados = []
    if tipo_busca['tipo'] == "Nome":
        resultados = logic.logic_buscar_jogo(db, 'nome', termo)
    elif tipo_busca['tipo'] == "Gênero":
        resultados = logic.logic_buscar_jogo(db, 'genero', termo)
    elif tipo_busca['tipo'] == "Plataforma":
        resultados = logic.logic_filtrar_jogos_por_plataforma(db, termo)

    if not resultados:
        exibir_erro("Nenhum resultado encontrado.")
        return
    console.print(f"\nResultados encontrados para '{termo}':")
    for jogo in resultados:
         console.print(f"  - [cyan]{jogo['nome']}[/cyan] (Gênero: {jogo['genero']}, Plataforma: {jogo['plataforma']})")
    pausar()

def ui_cadastrar_jogador():
    limpar_tela()
    exibir_titulo("Catálogo: 7. Cadastrar Jogador")
    nome = inquirer.text(message="Nome do jogador:")
    success, msg = logic.logic_cadastrar_jogador(db, nome)
    if success: exibir_sucesso(msg)
    else: exibir_erro(msg)

def ui_listar_jogadores():
    limpar_tela()
    exibir_titulo("Catálogo: 8. Listar Jogadores")
    jogadores = logic.logic_listar_jogadores(db)
    if not jogadores:
        exibir_erro("Nenhum jogador cadastrado.")
        return
    for nome in jogadores:
        console.print(f"  - [yellow]{nome}[/yellow]")
    pausar()

def ui_registrar_partida():
    limpar_tela()
    exibir_titulo("Catálogo: 9. Registrar Partida")
    nomes_jogadores = logic.logic_listar_jogadores(db)
    nomes_jogos = list(db["jogos"].keys())
    
    if not nomes_jogadores or not nomes_jogos:
        exibir_erro("É preciso ter pelo menos um jogador e um jogo cadastrado.")
        return
    perguntas = [
        inquirer.List('jogador', message="Qual jogador?", choices=nomes_jogadores),
        inquirer.List('jogo', message="Qual jogo?", choices=nomes_jogos),
        inquirer.Text('pontos', message="Pontuação:", validate=lambda _, x: x.isdigit() or "Digite apenas números")
    ]
    escolhas = inquirer.prompt(perguntas)
    if escolhas:
        pontos_int = int(escolhas['pontos'])
        success, msg = logic.logic_registrar_partida(db, escolhas['jogador'], escolhas['jogo'], pontos_int)
        if success: exibir_sucesso(msg)
        else: exibir_erro(msg)

def ui_exibir_historico_partidas():
    limpar_tela()
    exibir_titulo("Catálogo: 10. Histórico de Partidas")
    nomes_jogadores = logic.logic_listar_jogadores(db)
    if not nomes_jogadores:
        exibir_erro("Nenhum jogador cadastrado.")
        return
    escolha = inquirer.prompt([inquirer.List('jogador', message="Ver histórico de qual jogador?", choices=nomes_jogadores)])
    if not escolha: return
    
    nome_jogador = escolha['jogador']
    historico = logic.logic_exibir_historico_partidas(db, nome_jogador)
    if not historico:
        exibir_erro(f"Nenhuma partida encontrada para {nome_jogador}.")
        return
    console.print(f"\nHistórico de [yellow]{nome_jogador}[/yellow]:")
    for partida in historico:
        console.print(f"  - Jogo: [cyan]{partida['jogo']}[/cyan], Pontos: [magenta]{partida['pontos']}[/magenta]")
    pausar()

def ui_avaliar_jogo():
    limpar_tela()
    exibir_titulo("Catálogo: 11. Avaliar Jogo")
    nomes_jogos = list(db["jogos"].keys())
    if not nomes_jogos:
        exibir_erro("Nenhum jogo para avaliar.")
        return
    perguntas = [
        inquirer.List('jogo', message="Qual jogo avaliar?", choices=nomes_jogos),
        inquirer.List('nota', message="Nota (1 a 5):", choices=[1, 2, 3, 4, 5])
    ]
    escolhas = inquirer.prompt(perguntas)
    if escolhas:
        success, msg = logic.logic_avaliar_jogo(db, escolhas['jogo'], escolhas['nota'])
        if success: exibir_sucesso(msg)
        else: exibir_erro(msg)

def ui_calcular_media_avaliacoes():
    limpar_tela()
    exibir_titulo("Catálogo: 12. Média de Avaliações")
    nomes_jogos = list(db["jogos"].keys())
    if not nomes_jogos:
        exibir_erro("Nenhum jogo para calcular.")
        return
    escolha = inquirer.prompt([inquirer.List('jogo', message="Ver média de qual jogo?", choices=nomes_jogos)])
    if not escolha: return

    nome_jogo = escolha['jogo']
    media = logic.logic_calcular_media_avaliacoes(db, nome_jogo)
    if media == 0.0:
        console.print(f"O jogo [cyan]{nome_jogo}[/cyan] ainda não tem avaliações.")
    else:
        console.print(f"A média de [cyan]{nome_jogo}[/cyan] é [bold yellow]{media:.1f} estrelas[/bold yellow].")
    pausar()


#Principal
def main():
    global db
    db = database.carregar_banco_de_dados()
    
    while True:
        limpar_tela()
        exibir_titulo("Sistema de Controle de Jogos (RA4)")
        
        choices = [
            ("--- Gerenciar Jogos (Catálogo) ---", None),
            ("1. Cadastrar Jogo no Catálogo", ui_cadastrar_jogo),
            ("2. Listar Todos os Jogos", ui_listar_jogos),
            ("3. Editar Jogo", ui_editar_jogo),
            ("4. Excluir Jogo", ui_excluir_jogo),
            ("5/6. Buscar/Filtrar Jogos", ui_buscar_filtrar_jogos),
            ("--- Jogadores e Partidas ---", None),
            ("7. Cadastrar Jogador", ui_cadastrar_jogador),
            ("8. Listar Jogadores", ui_listar_jogadores),
            ("9. Registrar Partida", ui_registrar_partida),
            ("10. Ver Histórico de Partidas", ui_exibir_historico_partidas),
            ("--- Avaliações ---", None),
            ("11. Avaliar Jogo", ui_avaliar_jogo),
            ("12. Ver Média de Avaliações", ui_calcular_media_avaliacoes),
            ("--- Sair ---", "SAIR"),
        ]
        
        perguntas = [inquirer.List('escolha', message="Menu Principal", choices=[c[0] for c in choices], carousel=True)]
        resposta = inquirer.prompt(perguntas)
        if not resposta: break

        funcao_para_chamar = None
        for choice in choices:
            if choice[0] == resposta['escolha']:
                funcao_para_chamar = choice[1]
                break
        
        if funcao_para_chamar == "SAIR":
            console.print("[bold magenta]Até logo![/bold magenta]")
            break # Sai do programa
        elif funcao_para_chamar:
            funcao_para_chamar()

if __name__ == "__main__":
    main()
