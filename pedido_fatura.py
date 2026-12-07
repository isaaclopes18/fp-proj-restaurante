pedido = {}
descontos_promo = []


def adicionar_pedido(codigo, quantidade, ementa, pedido, cafes_gratis=0):
    codigo = codigo.strip().upper()
    if codigo not in ementa:
        print("Código de produto inexistente!")
        return False

    if ementa[codigo]["quantidade"] <= 0:
        print("Produto sem stock disponível!")
        return False

    if quantidade <= 0:
        quantidade = 1

    doses_disponiveis = ementa[codigo]["quantidade"]
    if codigo == "B05":
        doses_disponiveis -= cafes_gratis  # cafés já reservados pela promoção
    qtd_pedido = pedido.get(codigo, 0)

    if qtd_pedido + quantidade > doses_disponiveis:
        doses_restantes = doses_disponiveis - qtd_pedido
        if doses_restantes <= 0:
            print("Não há mais doses disponíveis para este artigo!")
        else:
            print(f"Stock insuficiente! Só pode adicionar mais {doses_restantes} dose(s).")
        return False

    pedido[codigo] = qtd_pedido + quantidade
    nome = ementa[codigo]["nome"]
    print(f"{quantidade}x '{nome}' adicionado(s) ao pedido")
    return True


def calcular_subtotal(pedido, ementa):
    subtotal = 0.0
    for codigo, quantidade in pedido.items():
        if codigo in ementa:
            subtotal += ementa[codigo]["preco"] * quantidade
    return subtotal


def calcular_descontos():
    total_desc = 0.0
    for tipo, codigo, valor in descontos_promo:
        total_desc += valor
    return total_desc


def calcular_taxa_entrega(valor_base):
    if valor_base <= 0:
        return 0.0
    if valor_base < 20.0:
        return 2.50
    return 0.0


def emitir_fatura(pedido, ementa, cafes_gratis):
    print("\n--- Fatura Take Away ---")
    categorias_ordem = ["entrada", "prato", "sobremesa", "bebida"]

    for cat in categorias_ordem:
        linhas_cat = []
        for codigo, qtd in pedido.items():
            if codigo in ementa and ementa[codigo]["categoria"].lower() == cat:
                artigo = ementa[codigo]
                preco_uni = artigo["preco"]
                total_artigo = preco_uni * qtd
                linhas_cat.append((codigo, artigo["nome"], qtd, preco_uni, total_artigo))

        if len(linhas_cat) > 0:
            print(f"\n[{cat.upper()}]")
            for codigo, nome, qtd, preco_unit, total_linha in linhas_cat:
                print(
                    f"  {codigo:<6} | {nome:<28} | Qtd: {qtd:<2} | "
                    f"Unit: {preco_unit:6.2f} € | Total: {total_linha:6.2f} €"
                )

    if cafes_gratis > 0:
        print(f"\n[OFERTA] {cafes_gratis}x Café grátis (0.00 €)")

    subtotal = calcular_subtotal(pedido, ementa)
    descontos = calcular_descontos()
    base = subtotal - descontos
    if base < 0:
        base = 0.0
    entrega = calcular_taxa_entrega(base)
    total = base + entrega

    print("\n--- Resumo ---")
    print(f"Subtotal:          {subtotal:.2f} €")
    print(f"Descontos:        -{descontos:.2f} €")
    print(f"Taxa de Entrega:   {entrega:.2f} €")
    print(f"Total:             {total:.2f} €")