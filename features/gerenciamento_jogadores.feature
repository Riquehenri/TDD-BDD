# language: pt
Funcionalidade: Gerenciamento de Jogadores

  Contexto:
    Dado que o banco de dados está inicializado

  Cenário: 3. Cadastrar um novo jogador
    Quando eu cadastro o jogador "Alice"
    Então o jogador "Alice" deve existir no sistema

  Cenário: 4. Listar todos os jogadores
    Dado existe o jogador "Alice"
    E existe o jogador "Bob"
    Quando eu solicito a lista de jogadores
    Então eu devo ver "Alice"
    E eu devo ver "Bob"