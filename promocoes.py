from pedido_fatura import calcular_subtotal, calcular_descontos

CODIGO_CAFE = "B05"


def doses_livres(codigo, ementa, pedido):
    return ementa[codigo]["quantidade"] - pedido.get(codigo, 0)


def tem_stock_cafe(ementa, pedido, cafes_gratis):
    if CODIGO_CAFE not in ementa:
        return False
    return doses_livres(CODIGO_CAFE, ementa, pedido) - cafes_gratis > 0


def tem_sobremesa_2por1(ementa, pedido):
    for codigo, artigo in ementa.items():
        if artigo["categoria"].lower() == "sobremesa" and doses_livres(codigo, ementa, pedido) >= 2:
            return True
    return False


def escolher_artigo(ementa, pedido, categoria, minimo, mostrar_ementa):
    while True:
        print(f"\n--- Escolha: {categoria} ---")
        mostrar_ementa(ementa, categoria)
        print("0 - Voltar")

        codigo = input("Introduza o código: ").strip().upper()

        if codigo == "0":
            return None

        if codigo not in ementa or ementa[codigo]["categoria"].lower() != categoria:
            print("Código inválido!")
        elif doses_livres(codigo, ementa, pedido) < minimo:
            print("Stock insuficiente! Escolha outro artigo.")
        else:
            return codigo


def cafe_gratis(ementa, pedido, cafes_gratis, mostrar_ementa):
    escolhas = []
    for categoria in ["entrada", "prato", "sobremesa"]:
        codigo = escolher_artigo(ementa, pedido, categoria, 1, mostrar_ementa)
        if codigo is None:
            print("Promoção cancelada.")
            return cafes_gratis
        escolhas.append(codigo)

    for codigo in escolhas:
        pedido[codigo] = pedido.get(codigo, 0) + 1
    print("Menu adicionado ao pedido com café grátis!")
    return cafes_gratis + 1


def promo_2por1_sobremesa(ementa, pedido, descontos_promo, mostrar_ementa):
    codigo = escolher_artigo(ementa, pedido, "sobremesa", 2, mostrar_ementa)
    if codigo is None:
        return
    pedido[codigo] = pedido.get(codigo, 0) + 2
    descontos_promo.append(("2por1", codigo, ementa[codigo]["preco"]))
    print(f"2x '{ementa[codigo]['nome']}' adicionados ao pedido, paga apenas 1!")


def verificar_promo_entrada(subtotal, promo_usada):
    return subtotal > 30 and not promo_usada


def menu_promo_entrada(ementa, pedido, mostrar_ementa):
    return escolher_artigo(ementa, pedido, "entrada", 1, mostrar_ementa)


def contar_categoria(ementa, pedido, categoria):
    total = 0
    for codigo, qtd in pedido.items():
        if ementa[codigo]["categoria"].lower() == categoria:
            total += qtd
    return total


def atualizar_promos(codigo_removido, ementa, pedido, descontos_promo, cafes_gratis, promo_usada):
    # descontos do produto retirado
    for desconto in descontos_promo.copy():
        tipo, codigo, valor = desconto
        if codigo == codigo_removido:
            descontos_promo.remove(desconto)
            if tipo == "entrada":
                promo_usada = False

    # a entrada grátis só se mantém se o pedido continuar acima de 30€
    for desconto in descontos_promo.copy():
        tipo, codigo, valor = desconto
        base = calcular_subtotal(pedido, ementa) - calcular_descontos()
        if tipo == "entrada" and base <= 30:
            pedido[codigo] -= 1
            if pedido[codigo] == 0:
                del pedido[codigo]
            descontos_promo.remove(desconto)
            promo_usada = False
            print("A entrada grátis foi retirada (pedido já não é superior a 30€).")

    # cada café grátis precisa de entrada + prato + sobremesa
    for categoria in ["entrada", "prato", "sobremesa"]:
        cafes_gratis = min(cafes_gratis, contar_categoria(ementa, pedido, categoria))

    return cafes_gratis, promo_usada