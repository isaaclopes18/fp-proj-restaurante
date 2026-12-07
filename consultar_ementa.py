import ler_ementa
ementa = ler_ementa.ementa

def mostrar_ementa(ementa, categoria=None):
    encontrou = False
    for codigo, artigo in ementa.items():
        if artigo["quantidade"] > 0:
            if categoria is None or artigo["categoria"].lower() == categoria.lower():
                encontrou = True
                print("----------------------------")
                print(f"Código: {codigo}")
                print(f"Produto: {artigo['nome']}")
                print(f"Categoria: {artigo['categoria']}")
                print(f"Preço: {float(artigo['preco']):.2f} €")
                print(f"Doses disponíveis: {artigo['quantidade']}")

    if not encontrou:
        print("Não foram encontrados produtos nesta categoria.")


def mostrar_dicionario_ementa(dados):
    if dados is None:
        return
    if len(dados) == 0:
        print("Não foram encontrados produtos com esse filtro.")
        return
    for codigo, artigo in dados.items():
        print("----------------------------")
        print(f"Código: {codigo}")
        print(f"Produto: {artigo['nome']}")
        print(f"Categoria: {artigo['categoria']}")
        print(f"Preço: {float(artigo['preco']):.2f} €")
        print(f"Doses disponíveis: {artigo['quantidade']}")

# consultar la lista de artigos completa
# consultar de manera filtrada
# O utilizador pode filtrar por categoria, preco (maior ou menor do que x), disponibilidade/quantidade
# Outras opcoes poderiam ser uma busqueda por nome ou mostar quantidade abaixo ou acima de x. Implementar se tivermos tempo

def consultar_ementa(): # interface principal mostrar ao usuario
    Consulta_valida = False
    while (Consulta_valida == False):
        Consulta = input(
                "Por favor, insira o numero que descreva o método de consulta desejado\n"
                "1. Ementa completa\n"
                "2. Ementa filtrada\n"
                "Tipo de consulta: "
                ).strip()
        match Consulta:
            case "1":
                Consulta_valida = True
                mostrar_ementa(ementa)
            case "2":
                Consulta_valida = True
                filtrado_ementa()
            case _:
                print("Erro. O carater inserido nao é valido. Por favor, volte a tentar.\n")

def filtrado_ementa():
    escolha_valida = False
    while escolha_valida == False:
        escolha = input(
            "Selecione o filtro que deseja aplicar:\n"
            "1. Categoria (Ex: entrada, sobremesa, etc)\n"
            "2. Preco\n"
            "3. Stock ou quantidade\n"
            "Escolha: "
        ).strip()
        match escolha:
            case "1":
                escolha_valida = True
                return(filtro_categoria())
            case "2":
                escolha_valida = True
                return(filtro_preco())
            case "3":
                escolha_valida = True
                return(filtro_stock())
            case _:
                print(
                    "Erro. O carater inserido nao é valido. Por favor, volte a tentar.\n"
                )

# O utilizador pode filtrar por categoria, preco (maior ou menor do que x), disponibilidade/quantidade
# Outras opcoes poderiam ser uma busqueda por nome 

def filtro_categoria():
    escolha_valida = False
    filtracao = {}
    while (escolha_valida == False):
        filtrado_categoria = input(
            "Seleccione a categoria da ementa para filtrar:\n"
            "1. Entrada\n"
            "2. Prato\n"
            "3. Sobremesa\n"
            "4. Bebida\n"
            "Escolha:(1-4) "
        ).strip()
        match filtrado_categoria: 
            case "1": filtrado_categoria = "entrada"

            case "2": filtrado_categoria = "prato"

            case "3": filtrado_categoria = "sobremesa"

            case "4": filtrado_categoria = "bebida"

            case _:
                print("O valor inserido nao é valido. Por favor, tentar de novo.")
                continue
        escolha_valida = True # Not really needed but left in here for cautioness. Technically the return will lets us exit the while. 
        for codigo, datos in ementa.items():
            if (datos["categoria"] == filtrado_categoria):
                filtracao[codigo] = datos
        return filtracao

def filtro_stock():
    escolha_valida = False
    filtracao = {}
    while (escolha_valida == False):
        filtrado_stock = input(
            "Seleccione como deseja filtrar o stock:\n"
            "1. Stock em existencia\n"
            "2. Fora do stock\n"
            "3. Maior ou igual a x\n"
            "4. Menor ou igual a x\n"
            "Escolha(1-4): "
        ).strip()
        if (filtrado_stock not in ("1", "2", "3", "4")):
            print("O valor inserido nao é valido. Por favor, tentar de novo")
            continue
        if (filtrado_stock in ("3","4")):
            try:
                x = int(input("Insira o valor de x para filtrar(só inteiros): "))
            except ValueError:
                print("O valor inserido nao é valido. Por favor, tentar de novo")
                continue
        escolha_valida = True 
        for codigo, datos in ementa.items():
            stock_prato = datos["quantidade"]    
            match filtrado_stock:
                case "1":
                    condicion = stock_prato > 0
                case "2": condicion = stock_prato == 0
                case "3": condicion = stock_prato >= x
                case "4": condicion = stock_prato <= x   
            if condicion:
                filtracao[codigo] = datos
        return filtracao

def filtro_preco():
    escolha_valida = False
    filtracao = {}
    while (escolha_valida == False):
        filtrado_preco = input(
            "Seleccione como deseja filtrar o preco:\n"
            "1. Preco igual ou acima de x\n"
            "2. Preco igual ou debaixo de x\n"
            "3. Preco igual a x\n"
            "Escolha(1-3): "
        ).strip()
        if (filtrado_preco not in ("1", "2", "3")):
            print("O valor inserido nao é valido. Por favor, tentar de novo")
            continue
        else:
            try:
                x = float(input("Insira o valor de x para filtrar(só inteiros): "))
            except ValueError:
                print("O valor inserido nao é valido. Por favor, tentar de novo")
                continue
        escolha_valida = True 
        for codigo, datos in ementa.items():
            preco_prato = datos["preco"]    
            match filtrado_preco:
                case "1": condicion = preco_prato >= x
                case "2": condicion = preco_prato <= x
                case "3": condicion = preco_prato == x 
            if condicion:
                filtracao[codigo] = datos
        return filtracao