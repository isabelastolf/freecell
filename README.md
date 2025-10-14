# Sobre
    Este projeto é um jogo FreeCell, meu jogo favorito, companheiro durante trajetos em transportes públicos.

# Requisitos Funcionais
- baralho com 52 cartas, com 4 naipes e 13 valores 
A 2 3 4 5 6 7 8 9 10 J Q K Paus
A 2 3 4 5 6 7 8 9 10 J Q K Espadas
A 2 3 4 5 6 7 8 9 10 J Q K Ouros
A 2 3 4 5 6 7 8 9 10 J Q K Copas

- tabuleiro com 52 cells para cartas, 4 free cells, 4 Foundation piles que aceitam apenas Ás (e depois em cada Ás, aceita só 2 de igual naipe [...]) 
7 - 7 - 7 - 7 - 6 - 6 - 6 - 6

- regras:
    - caso haja uma tentativa, é necessário validar:
        - quantas cartas podem ser mexidas:
            - se o *conjunto* de cartas é válido
            - se a *quantidade* de cartas é válida (pode mexer apenas a quantidade de free cells +1)
    - no tabuleiro principal, cartas só podem se movimentar se forem para:
        - uma carta de maior valor e naipe de outra cor
        - uma coluna sem nenhuma carta
    
- Classes
    - Cartas: toda carta possui um valor e um naipe;
        Ex: [A, Espadas]
        - Naipe: todo naipe possui 13 cartas;
            - Cor: dois naipes são pretos, dois naipes são vermelhos
        - Valor: todo valor se repete 4 vezes;

        

    - Table: conjunto de 8 arrays (cada linha possível)
        - aqui moram as regras sobre quantas e quais cartas acontecem

            [x, x, x, x, x, x, x, x, x, x, x, x, x, x, x, x, x, x, x] 
            [x, x, x, x, x, x, x, x, x, x, x, x, x, x, x, x, x, x, x] 
            [x, x, x, x, x, x, x, x, x, x, x, x, x, x, x, x, x, x, x] 
            [x, x, x, x, x, x, x, x, x, x, x, x, x, x, x, x, x, x, x]
            [x, x, x, x, x, x, x, x, x, x, x, x, x, x, x, x, x, x, x]
            [x, x, x, x, x, x, x, x, x, x, x, x, x, x, x, x, x, x, x]
            [x, x, x, x, x, x, x, x, x, x, x, x, x, x, x, x, x, x, x]
            [x, x, x, x, x, x, x, x, x, x, x, x, x, x, x, x, x, x, x]

    - Free Cells: célula que aceita qualquer carta. Quanto mais free cells, maior a movimentação que pode ser feita na table.
        - Todo movimento verifica quantas vacâncias existem, e permite movimento x + 1, sendo x = free cells

    - Foundation piles: espaços que aceitam qualquer As, e quando houver um As, aceita apenas a carta seguinte do mesmo naipe.
        - Quando um As for clicado, mover ele para uma foundation pile.

    - Jogo: inicia com as 52 peças na table
        - Quando uma carta for clicada:
            - Este naipe está presente na foundation pile?
                - Sim: O valor anterior ao desta carta está presente na foundation pile?
                    - Sim: adicionar carta na pilha.
                - Não: a combinação valor-cor cabe em outra tail de alguma pilha na table?
                    - Sim: mover para a tail da pilha em questão
                    - Não: existem colunas vazias?
                        - Sim: mover para coluna vazia
                        - Não: existem freecells vazios?
                            - Sim: mover para freecell
                            - Não: não mover
        - Cada tentativa de movimentação:
            - deve verificar se há free cells suficientes para a quantidade movimentada:
                - Sim: verifica se a carta-destino preenche os requisitos
                    - Sim: move as cartas
                    - Não: não move as cartas
                - Não: não move as cartas
        - Verifica andamento:
            - Existem cartas na table?
                - Sim: segue o jogo
                - Não: existem cartas nas cells?
                    - Sim: continue
                    - Não: fim de jogo (todas as cartas estão nas foundation piles)
            Ou
            - Quantas cartas estão nas Foundation piles? Se 52, fim de jogo.
        



