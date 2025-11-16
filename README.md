Desafio de Automação Digital: Gestão de Peças, Qualidade e Armazenamento


O Projeto de Automação Digital permite que peças sejam selecionadas de acordo com seu peso, cor e comprimento. Se a peça atender às regras de qualificação, esta será aprovada; caso contrario, ou seja, se tiver alguma caracteristica que nao esteja dentro do padrão estipulado, a peça entao torna-se reprovada.


Funcionalidades:
-  Cadastrar peças de acordo com o padrao especificado (peso entre 95g e 105g, cor azul ou verde, comprimento entre 10cm e 20cm).
-  Seleção de peças que atendam às regras de forma automatica.
-  Armazenar as peças aprovadas em caixas com capacidade de 10 peças por caixa.
-  Opcoes para listar, remover peças e visualizar caixas.

Como rodar o programa (passo a passo para executar em Python)

  1- Primeiro, é necessario ter baixado e instalado o programa Python em sua máquina. 
  2- Em segundo lugar, abra o terminal: no meu caso eu abri tanto no Prompt de Comando quanto no VS Code, mas optei por prosseguir com o VS Code. 
  3- Em seguida, abra o arquivo previamente gerado com final Py (e não com final text), "meucodigo.py".
  4- Execute o programa com o comando:
  python meucodigo.py


Exemplos de Uso:

- Clicando no botão "Play", podemos ver o código funcionando.

Entrada do Usuario:

ID da peça: 1
Peso da peça (g): 102
Cor da peça: verde
Comprimento da peça (cm): 15



Saída do programa:

Peça Aprovada!


Entrada de usuários com peças fora do padrao:

ID da peça: 31
Peso da peça (g): 90
Cor da peça: vermelho
Comprimento da peça (cm): 8

Saída do programa:
Peça Reprovada. Motivos: Peso fora do padrão, Cor inválida, Comprimento fora do padrão


Estrutura do Menu
1: Cadastrar nova peça
2: Listar peças cadastradas
3: Remover peça cadastrada
4: Listar caixas fechadas
5: Gerar relatório final (em desenvolvimento)
6: Sair do programa


Dessa forma, de acordo com o código elaborado na linguagem Python, conseguimos executar com sucesso e exatidão a proposta solicitada.

