import os
import json
from rich.console import Console

console = Console()
DB_FILE = "projeto_ra4_db.json" # Nome do DB 

def carregar_banco_de_dados():
    estrutura_limpa = {
        "jogos": {},      
        "jogadores": {},  
        "partidas": []    
    }

    if not os.path.exists(DB_FILE):
        return estrutura_limpa
    
    try:
        with open(DB_FILE, 'r', encoding='utf-8') as f:
            data = json.load(f)
            # Garante que todas as chaves principais existam
            data.setdefault("jogos", {})
            data.setdefault("jogadores", {})
            data.setdefault("partidas", [])
            
            # Remove dados obsoletos, se existirem
            if "users" in data:
                del data["users"]
                
            return data
    except (json.JSONDecodeError, FileNotFoundError):
        console.print(f"[bold red]Erro ao ler {DB_FILE}. Um novo arquivo será criado.[/bold red]")
        return estrutura_limpa

def salvar_banco_de_dados(db_data):
    # Salva o banco de dados no arquivo JSON
    try:
        with open(DB_FILE, 'w', encoding='utf-8') as f:
            json.dump(db_data, f, indent=4, ensure_ascii=False)
    except IOError as e:
        console.print(f"[bold red]Erro ao salvar banco de dados: {e}[/bold red]")