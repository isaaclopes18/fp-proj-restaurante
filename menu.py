import promocoes
from ler_ementa import ementa, ficheiro, guardar_ementa
from consultar_ementa import (mostrar_ementa, mostrar_dicionario_ementa,
                              filtro_preco, filtro_stock)
from pedido_fatura import (pedido, descontos_promo, adicionar_pedido, calcular_subtotal,
                           calcular_descontos, calcular_taxa_entrega, emitir_fatura)

promo_usada = False
cafes_gratis = 0


def menu_principal():
    global promo_usada, cafes_gratis
    while True:
        print("\n--- Take Away ---")
        print("1 - Abrir Ementa")
        print("2 - Ver Promoções")
        print("3 - Ver Pedido")
        print("0 - Sair")

        opcao = input("Escolha uma opcao: ").strip()

        if opcao == "1":
            menu_ementa()
        elif opcao == "2":
            menu_promo()
        elif opcao == "3":
            ver_pedido()
        elif opcao == "0":
            pedido.clear()
            descontos_promo.clear()
            cafes_gratis = 0
            promo_usada = False
            guardar_ementa(ficheiro, ementa)
            print("A encerrar a aplicação. Até à próxima!")
            break
        else:
            print("Opção inválida! Tente novamente.")


def ementa_filtrada():
    while True:
        print("\n--- Ementa Filtrada ---")
        print("1 - Entradas")
        print("2 - Pratos Principais")
        print("3 - Sobremesas")
        print("4 - Bebidas")
        print("5 - Filtrar por Preço")
        print("6 - Filtrar por Stock / Quantidade")
        print("0 - Voltar")

        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            mostrar_ementa(ementa, "entrada")
            opcoes_ementa()
        elif opcao == "2":
            mostrar_ementa(ementa, "prato")
            opcoes_ementa()
        elif opcao == "3":
            mostrar_ementa(ementa, "sobremesa")
            opcoes_ementa()
        elif opcao == "4":
            mostrar_ementa(ementa, "bebida")
            opcoes_ementa()
        elif opcao == "5":
            resultado = filtro_preco(ementa)
            mostrar_dicionario_ementa(resultado)
            opcoes_ementa()
        elif opcao == "6":
            resultado = filtro_stock(ementa)
            mostrar_dicionario_ementa(resultado)
            opcoes_ementa()
        elif opcao == "0":
            print("A voltar ao menu da ementa...")
            break
        else:
            print("Opção inválida! Tente novamente.")


def menu_ementa():
    while True:
        print("\n--- Ementa ---")
        print("1 - Ver Ementa Completa")
        print("2 - Ementa Filtrada")
        print("0 - Voltar")

        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            mostrar_ementa(ementa)
            opcoes_ementa()
        elif opcao == "2":
            ementa_filtrada()
        elif opcao == "0":
            print("A voltar ao menu principal...")
            break
        else:
            print("Opção inválida! Tente novamente.")


def menu_promo():
    global cafes_gratis
    while True:
        print("\n--- Promoções ---")
        if promocoes.tem_stock_cafe(ementa, pedido, cafes_gratis):
            print("1 - Café grátis (Entrada + Prato + Sobremesa)")
        if promocoes.tem_sobremesa_2por1(ementa, pedido):
            print("2 - Leve 2 sobremesas iguais e pague 1")
        print("0 - Voltar")

        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            if not promocoes.tem_stock_cafe(ementa, pedido, cafes_gratis):
                print("Sem stock de cafe, por favor tente outra promoção ou algo da nossa ementa")
            else:
                cafes_gratis = promocoes.cafe_gratis(ementa, pedido, cafes_gratis, mostrar_ementa)
        elif opcao == "2":
            if not promocoes.tem_sobremesa_2por1(ementa, pedido):
                print("Sem stock de sobremesas para esta promoção, por favor tente outra promoção ou algo da nossa ementa")
            else:
                promocoes.promo_2por1_sobremesa(ementa, pedido, descontos_promo, mostrar_ementa)
        elif opcao == "0":
            print("A voltar ao menu principal...")
            break
        else:
            print("Opção inválida! Tente novamente.")


def ver_pedido():
    global promo_usada, cafes_gratis
    while True:
        print("\n--- Pedido ---")
        if len(pedido) == 0 and cafes_gratis == 0:
            print("O pedido está vazio.")
            print("0 - Voltar e continuar a comprar")
            opcao = input("Escolha uma opção: ").strip()
            if opcao == "0":
                print("A voltar ao menu principal...")
                break
            else:
                print("Opção inválida! Tente novamente.")
            continue

        for codigo, qtd in pedido.items():
            artigo = ementa[codigo]
            print(f"{codigo} - {artigo['nome']} | Qtd: {qtd} | {artigo['preco'] * qtd:.2f} €")

        if cafes_gratis > 0:
            print(f"Oferta: {cafes_gratis}x Café grátis (0.00 €)")

        subtotal = calcular_subtotal(pedido, ementa)
        descontos = calcular_descontos()
        base = subtotal - descontos
        if base < 0:
            base = 0.0
        entrega = calcular_taxa_entrega(base)
        total = base + entrega

        print(f"Subtotal: {subtotal:.2f} € | Descontos: -{descontos:.2f} € | Entrega: {entrega:.2f} € | Total: {total:.2f} €")

        print("0 - Voltar e continuar a comprar")
        print("1 - Retirar produto")
        print("2 - Eliminar pedido")
        print("3 - Prosseguir para pagamento")
        if promocoes.verificar_promo_entrada(base, promo_usada):
            print("4 - Como o seu pedido é superior a 30€, tem uma entrada grátis, escolha esta opção para usufruir desta promoção")

        opcao = input("Escolha uma opção: ").strip()

        if opcao == "0":
            print("A voltar ao menu principal...")
            break
        elif opcao == "1":
            cod_remover = input("Introduza o código do produto a retirar: ").strip().upper()
            if cod_remover in pedido:
                del pedido[cod_remover]
                print("Produto retirado do pedido.")
                cafes_gratis, promo_usada = promocoes.atualizar_promos(
                    cod_remover, ementa, pedido, descontos_promo, cafes_gratis, promo_usada)
            else:
                print("Esse produto não está no pedido.")
        elif opcao == "2":
            pedido.clear()
            descontos_promo.clear()
            cafes_gratis = 0
            promo_usada = False
            print("Pedido eliminado.")
        elif opcao == "3":
            emitir_fatura(pedido, ementa, cafes_gratis)
            for codigo, qtd in pedido.items():
                ementa[codigo]["quantidade"] -= qtd
            if cafes_gratis > 0 and "B05" in ementa:
                ementa["B05"]["quantidade"] -= cafes_gratis
            pedido.clear()
            descontos_promo.clear()
            cafes_gratis = 0
            promo_usada = False
            print("Pagamento concluído e stock atualizado!")
            break
        elif opcao == "4" and promocoes.verificar_promo_entrada(base, promo_usada):
            codigo = promocoes.menu_promo_entrada(ementa, pedido, mostrar_ementa)
            if codigo is not None:
                pedido[codigo] = pedido.get(codigo, 0) + 1
                descontos_promo.append(("entrada", codigo, ementa[codigo]["preco"]))
                promo_usada = True
                print("Oferta adicionada ao carrinho.")
        else:
            print("Opção inválida! Tente novamente.")


def opcoes_ementa():
    while True:
        print("\n--- Opções ---")
        print("1 - Adicionar produto ao pedido")
        print("0 - Voltar")

        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            codigo = input("Introduza o código do produto: ").strip().upper()
            qtd_texto = input("Introduza a quantidade: ").strip()
            if qtd_texto.isdigit():
                adicionar_pedido(codigo, int(qtd_texto), ementa, pedido, cafes_gratis)
            else:
                print("Quantidade inválida!")
        elif opcao == "0":
            break
        else:
            print("Opção inválida! Tente novamente.")