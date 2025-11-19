# language: pt
Funcionalidade: Gerenciamento de Jogos no Catálogo

  Contexto:
    Dado que o banco de dados está inicializado

  Cenário: 1. Cadastrar um novo jogo com sucesso
    Quando eu cadastro um novo jogo com nome "The Witcher 3", gênero "RPG" e plataforma "PC"
    Então o jogo "The Witcher 3" deve existir no catálogo

  Cenário: 2. Listar todos os jogos
    Dado existe um jogo "The Witcher 3" com gênero "RPG" e plataforma "PC"
    E existe um jogo "Stardew Valley" com gênero "Simulação" e plataforma "PC"
    Quando eu solicito a lista de todos os jogos
    Então eu devo ver "The Witcher 3"
    E eu devo ver "Stardew Valley"

  Cenário: 11. Editar informações de um jogo existente
    Dado existe um jogo "The Witcher 3" com gênero "RPG" e plataforma "PC"
    Quando eu edito o jogo "The Witcher 3" para ter o gênero "RPG de Ação" e plataforma "PC/PS4"
    Então o jogo "The Witcher 3" deve ter o gênero "RPG de Ação"

  Cenário: 12. Excluir um jogo do catálogo
    Dado existe um jogo "The Witcher 3" com gênero "RPG" e plataforma "PC"
    Quando eu excluo o jogo "The Witcher 3"
    Então o jogo "The Witcher 3" não deve mais existir no catálogo

  Cenário: 9a. Buscar jogo por nome
    Dado existe um jogo "The Witcher 3" com gênero "RPG" e plataforma "PC"
    Quando eu busco pelo nome "Witcher"
    Então eu devo encontrar "The Witcher 3"

  Cenário: 9b. Buscar jogo por gênero
    Dado existe um jogo "The Witcher 3" com gênero "RPG" e plataforma "PC"
    E existe um jogo "Cyberpunk 2077" com gênero "RPG" e plataforma "PC"
    Quando eu busco pelo gênero "RPG"
    Então eu devo encontrar "The Witcher 3"
    E eu devo encontrar "Cyberpunk 2077"

  Cenário: 10. Filtrar jogos por plataforma
    Dado existe um jogo "The Witcher 3" com gênero "RPG" e plataforma "PC"
    E existe um jogo "God of War" com gênero "Ação" e plataforma "PS4"
    Quando eu filtro pela plataforma "PC"
    Então eu devo encontrar "The Witcher 3"
    E eu não devo encontrar "God of War"