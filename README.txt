# README - Informações sobre o trabalho

Este ficheiro tem a identificação do grupo e instruções e informações
necessárias para os utilizadores testarem e avaliarem o trabalho.

GRUPO: P1N  (Preenche aqui o nome do grupo (tipo P17X))


## Informações Gerais (NÃO ALTERAR)

O código tem de ser fornecido em ficheiros Python, em codificação UTF-8,
e tem de ser executável num ambiente Unix standard (Linux, WSL ou MacOS).


## Instalação

O programa não requer a instalação de bibliotecas externas. Utiliza apenas módulos standard da biblioteca nativa do Python 3 (sys, pathlib). Requisitos: Python 3.10 ou superior.


## Executar o programa

Para executar o programa no terminal Unix/Linux/WSL, utilize o seguinte comando: 
python3 prog.py ementa.txt 
Nota: Caso o nome do ficheiro de ementa não seja fornecido na linha de comandos, o programa tenta carregar automaticamente por defeito o ficheiro "ementa.txt" na mesma pasta.


## Funcionalidades base

[X] Ler a ementa: IMPLEMENTADO COMPLETO 
    - Leitura e parsing do ficheiro CSV/TXT com tratamento defensivo de erros (FileNotFoundError, ValueError) e argumento de linha de comandos (sys.argv). 
    
[X] Consultar a ementa: IMPLEMENTADO COMPLETO 
    - Visualização da ementa completa e suporte a múltiplos filtros configuráveis pelo utilizador (por Categoria, Preço Máximo/Mínimo e Nível de Stock). 

[X] Adicionar artigo ao pedido: IMPLEMENTADO COMPLETO 
    - Validação de existência do código do artigo, quantidade válida e garantia de que a soma pedida não excede as doses em stock. 
    
[X] Consultar o pedido: IMPLEMENTADO COMPLETO 
    - Listagem detalhada do carrinho com códigos, nomes, quantidades, preços unitários, subtotal, taxa de entrega estimada e total a pagar. 
    
[X] Aplicar taxa de entrega: IMPLEMENTADO COMPLETO 
    - Aplicação automática da taxa de 2.50 € para pedidos &lt; 20.00 € e taxa grátis (0.00 €) para pedidos &gt;= 20.00 € em todos os cálculos do programa. 
    
[X] Pagar e emitir fatura: IMPLEMENTADO COMPLETO 
    - Apresentação da fatura organizada sequencialmente pelas 4 categorias ("entrada", "prato", "sobremesa", "bebida"), com dedução automática de stock e limpeza do carrinho pós-pagamento. 

[X] Terminar e guardar as doses disponíveis: IMPLEMENTADO COMPLETO 
    - Gravação persistente e automática no ficheiro original ou indicado ao selecionar a opção "0 - Sair" no menu principal. 
    
[X] Interface e robustez: IMPLEMENTADO COMPLETO 
    - Ciclos interativos com tratamento de exceções (try-except) para inputs inválidos de texto/números, normalização de códigos (.upper()) e mensagens claras de aviso.


## Funcionalidades extra

1. Quantidade Padrão no Pedido: Ao adicionar um produto ao pedido, se o utilizador premir ENTER sem digitar um valor, o programa assume automaticamente a quantidade de 1 dose. 
2. Sistema de Promoções Avançado: 
    - Oferta de Entrada: Pedidos superiores a 30.00 € têm direito a escolher uma entrada gratuita. 
    - Combo Café Grátis: Pedido com Entrada + Prato + Sobremesa oferece o café (código B05). 
    - Promoção 2 por 1 nas Sobremesas: Leve 2 sobremesas iguais e pague apenas 1. 
    - Atualização Dinâmica: Se o utilizador remover um artigo e o subtotal descer dos 30.00 €, o programa retira a oferta automaticamente para prevenir fraudes. 
    
3. Filtragem Multicritério Avançada: Filtros por intervalo de preço (&gt;= x, &lt;= x, == x) e disponibilidade exacta de stock.


## Casos de teste

1. Teste de Leitura de Ficheiro Inexistente / Argumentos:
   - Comando: `python3 prog.py ficheiro_que_nao_existe.txt`
   - Resultado esperado: Apresenta mensagem amigável de erro de ficheiro não encontrado e encerra graciosamente sem crashar.

2. Teste de Adição com Limite de Stock:
   - Ação: Escolher um artigo com poucas doses (ex: P06 com 5 doses em stock) e tentar pedir 10 unidades.
   - Resultado esperado: O programa avisa que o stock é insuficiente e informa que só pode adicionar até 5 doses.

3. Teste do Limiar da Taxa de Entrega:
   - Ação A: Criar um pedido no valor de 18.50 €.
   - Resultado A: Subtotal = 18.50 €, Taxa de Entrega = 2.50 €, Total = 21.00 €. Avisa que faltam 1.50 € para entrega grátis.
   - Ação B: Adicionar mais um item (ex: bebida de 2.00 €) perfazendo 20.50 €.
   - Resultado B: Subtotal = 20.50 €, Taxa de Entrega = 0.00 € (GRÁTIS), Total = 20.50 €.

4. Teste de Emissão de Fatura e Persistência pós-Sair:
   - Ação: Adicionar 2x Bacalhau à Brás (P01) com 14 doses originais, emitir fatura e sair do programa (Opção 0).
   - Resultado esperado: A fatura exibe o artigo sob a categoria [PRATO]. Ao reabrir o ficheiro `ementa.txt`, as doses do P01 aparecem atualizadas para 12.

5. Teste de Robustez de Inputs:
   - Ação: Digitar "duas" no menu ou "abc" na quantidade.
   - Resultado esperado: Capturado pelo try-except com mensagem "Quantidade inválida!" sem interromper a execução do programa.
