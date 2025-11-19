# language: pt
Funcionalidade: Ações de Jogos e Partidas

  Contexto:
    Dado que o banco de dados está inicializado
    E existe o jogador "Alice"
    E existe o jogador "Bob"
    E existe um jogo "The Witcher 3" com gênero "RPG" e plataforma "PC"
    E existe um jogo "Stardew Valley" com gênero "Simulação" e plataforma "PC"

  Cenário: 5. Registrar uma nova partida
    Quando "Alice" registra uma partida de "The Witcher 3" com 100 pontos
    Então deve existir um registro de partida para "Alice" e "The Witcher 3" com 100 pontos
    
  Cenário: 6. Exibir histórico de partidas de um jogador
    Dado "Alice" registrou uma partida de "The Witcher 3" com 100 pontos
    E "Alice" registrou uma partida de "Stardew Valley" com 50 pontos
    Quando eu peço o histórico de partidas de "Alice"
    Então eu devo ver "The Witcher 3"
    E eu devo ver "Stardew Valley"

  Cenário: 7. Avaliar um jogo
    Quando "Alice" avalia "The Witcher 3" com nota 5
    Então o jogo "The Witcher 3" deve ter a avaliação [5]

  Cenário: 8. Calcular média de avaliações de um jogo
    Dado "Alice" avaliou "The Witcher 3" com nota 5
    E "Bob" avaliou "The Witcher 3" com nota 3
    Quando eu calculo a média de avaliações de "The Witcher 3"
    Então a média deve ser 4.0