# Projeto RA4: Sistema de Controle de Jogos (TDD & BDD)

## Sobre o Projeto

Este projeto implementa um **Sistema de Controle de Jogos** focado no gerenciamento de um catálogo de jogos, jogadores, partidas e avaliações.

O desenvolvimento foi guiado pelas metodologias **TDD (Test-Driven Development)** e **BDD (Behavior-Driven Development)**. O objetivo foi garantir que os testes fossem escritos antes da implementação do código funcional, assegurando a qualidade, testabilidade e uma clara separação de responsabilidades na arquitetura do software.

---

## Funcionalidades Implementadas

O sistema implementa 12 funcionalidades de gerenciamento. A lógica de negócios de cada funcionalidade está isolada em `logic.py` e é coberta por testes.

- **Gerenciamento de Jogos:**

  1.  Cadastrar jogo
  2.  Listar todos os jogos
  3.  Editar informações do jogo
  4.  Excluir jogo do catálogo

- **Gerenciamento de Jogadores:** 7. Cadastrar jogador 8. Listar jogadores

- **Ações e Estatísticas:** 9. Registrar partida 10. Exibir histórico de partidas 11. Avaliar jogo 12. Calcular média de avaliações

- **Busca e Filtros:** 5. Buscar jogo por nome ou gênero 6. Filtrar jogos por plataforma

---

## Metodologias: Onde TDD e BDD foram usados

O projeto foi construído sobre uma fundação de testes, separando o "o quê" (BDD) do "como" (TDD).

### TDD (Test-Driven Development)

O TDD foi a metodologia usada para construir a "lógica pura" do sistema. Para cada uma das 12 funcionalidades, um teste unitário foi escrito _antes_ da implementação da função, seguindo o ciclo "Red-Green-Refactor".

- **Onde está?** No arquivo `tests/test_logic.py`.
- **Ferramenta:** `pytest`.
- **Propósito:** Garantir que cada "peça" individual do sistema (cada função no arquivo `logic.py`) funcione corretamente de forma isolada (Ex: `test_cadastrar_jogo_sucesso`).

### BDD (Behavior-Driven Development)

O BDD foi utilizado para validar o **comportamento** do sistema do ponto de vista do usuário, descrevendo cenários de uso em linguagem natural.

- **Onde está?** Na pasta `features/`.
- **Arquivos:** Os arquivos `.feature` (como `gerenciamento_jogos.feature`) descrevem os cenários em português. O arquivo `features/steps/steps_projeto.py` "traduz" esses cenários para código Python que executa os testes.
- **Ferramenta:** `behave`.
- **Propósito:** Garantir que as funcionalidades se comportam como esperado em cenários de uso real (Ex: "Dado que o jogador 'Alice' existe, Quando ela avalia o jogo 'Jogo X' com nota 5, Então a média de avaliações do 'Jogo X' deve ser 5.0").

---

## Estrutura do Projeto

A arquitetura do projeto foi desenhada para separar estritamente as responsabilidades (Interface, Lógica e Testes):

```bash
TDD-BDD/
│
├── __init__.py       # (Necessário para o TDD/Pytest)
├── logic.py          # (O "Cérebro" - Lógica pura, testada pelo TDD)
├── main.py           # (A "Interface" - Interação com o usuário)
├── database.py       # (A "Memória" - Funções para salvar/carregar o JSON)
├── requirements.txt  # (Dependências do projeto)
├── Readme.md         # (Este arquivo)
├── Evi               # (Prints das Evidências)
│
├── features/         # (Pasta do BDD)
│   │
│   ├── environment.py  # (Configura o BDD antes dos testes)
│   │
│   ├── acoes_partidas.feature
│   ├── gerenciamento_jogadores.feature
│   ├── gerenciamento_jogos.feature
│   │
│   └── steps/        # (Implementação dos passos BDD)
│       │
│       └── steps_projeto.py  # (O "Tradutor" dos .feature)
│
└── tests/            # (Pasta do TDD)
    │
    ├── __init__.py   # (Necessário para o TDD/Pytest)
    └── test_logic.py   # (Os 12 testes unitários)
```
