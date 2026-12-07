import ler_ementa
ementa = ler_ementa.ementa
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