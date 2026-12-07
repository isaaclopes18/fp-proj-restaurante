# GRUPO: P1N

# Desenvolvam o trabalho neste ficheiro.
# Podem criar outros ficheiros e importá-los aqui.

import sys
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parent

pedido = {}
promo_usada = False

def ler_ementa(fname, collection):
    filepath = Path(fname)
    if not filepath.is_absolute() and len(filepath.parts) == 1:
        filepath = BASE_DIR / filepath

    with open(filepath) as file:
        file.readline()
        i = 1 
        for line in file:
            line = line.strip("\n")
            elementos_separados = line.split(",")
            collection[elementos_separados[0]] = {
                    "prato": elementos_separados[1], 
                    "categoria": elementos_separados[2], 
                    "preco": float(elementos_separados[3]), 
                    "quantidade": int(elementos_separados[4])
                    }

ementa = {} # aqui está a ementa guardada. É um diccionario anidado, entao para acceder aos elementos fazemos ementa[codigo][qualidade]. Sendo qualidade prato, categoria, preco, etc 
if len(sys.argv) < 2:
    ficheiro = "ementa.txt"
else:
    ficheiro = sys.argv[1]

ler_ementa(ficheiro,ementa)

def mostrar_ementa(ementa, categoria=None):
    encontrou = False
    for codigo, artigo in ementa.items():
        if categoria is None or artigo["categoria"].lower() == categoria.lower():
            encontrou = True
            print("----------------------------")
            print(f"Código: {codigo}")
            print(f"Produto: {artigo['prato']}")
            print(f"Categoria: {artigo['categoria']}")
            print(f"Preço: {artigo['preco']:.2f} €")
            print(f"Doses disponíveis: {artigo['quantidade']}")

        if not encontrou:
            print("Não foram encontrados produtos nesta categoria.")

def adicionar_pedido(codigo, quantidade, ementa, pedido):
    codigo = codigo.strip().upper()
    if codigo not in ementa:
        print("Código de produto inexistente!")
        return False

    if quantidade <= 0:
        quantidade = 1
    doses_disponiveis = ementa[codigo]["quantidade"]
    qtd_pedido = pedido.get(codigo, 0)

    if qtd_pedido + quantidade > doses_disponiveis:
        doses_restantes = doses_disponiveis - qtd_pedido

        if doses_restantes <= 0:
            print("Não há mais doses disponíveis para este artigo!")

        else:
            print(f"Stock insuficiente! Só pode adicionar mais {doses_restantes} dose(s).")

        return False

    pedido[codigo] = qtd_pedido + quantidade
    nome = ementa[codigo]["prato"]
    print(f"{quantidade}x '{nome}' adicionado(s) ao pedido")
    return True

# calcular total

def calcular_subtotal(pedido, ementa):
    subtotal = 0.0
    for codigo, quantidade in pedido.items():
        if codigo in ementa:
            subtotal += ementa[codigo]["preco"] * quantidade
    return subtotal

def calcular_taxa_entrega(subtotal):
    if subtotal == 0:
        return 0.0
    if subtotal < 20.0:
        return 2.50
    return 0.0

def calcular_total(subtotal):
    return subtotal + calcular_taxa_entrega(subtotal)

# PROMO

def verificar_promo_entrada(subtotal, promo_usada):
    return subtotal > 30 and not promo_usada

def emitir_fatura(pedido, ementa):
    print("--- Fatura Take Away ---")
    categorias_ordem = ["entrada", "prato", "sobremesa", "bebida"]

    for cat in categorias_ordem:            # pedi ajuda a ai para esta parte
        linhas_cat = []
        for codigo, qtd in pedido.items():
            if codigo in ementa and ementa[codigo]["categoria"].lower() == cat:
                artigo = ementa[codigo]
                preco_uni = artigo["preco"]
                total_artigo = preco_uni * qtd
                linhas_cat.append((codigo, artigo["prato"], qtd, preco_uni, total_artigo))

        if len(linhas_cat) > 0:
            print(f"\n[{cat.upper()}]")
            for codigo, nome, qtd, preco_unit, total_linha in linhas_cat:
                print(
                    f"  {codigo:<6} | {nome:<22} | Qtd: {qtd:<2} | "
                    f"Unit: {preco_unit:6.2f} € | Total: {total_linha:6.2f} €"
                )

    subtotal = calcular_subtotal(pedido, ementa)
    entrega = calcular_taxa_entrega(subtotal)
    total = calcular_total(subtotal)

    print("--- Resumo ---")
    print(f"Subtotal:          {subtotal:.2f} €")
    print(f"Taxa de Entrega:   {entrega:.2f} €")
    print(f"Total:             {total:.2f} €")

# MENUS

def menu_principal():
    global promo_usada
    while True:
        print("--- Take Away ---")
        print("1 - Abrir Ementa")
        print("2 - Ver Promoções")
        print("3 - Ver Pedido")
        print("0 - Sair")

        opcao = input("Escolha uma opcao: ")

        if opcao == "1":
            menu_ementa()
        elif opcao == "2":
            menu_promo()
        elif opcao == "3":
            ver_pedido()
        elif opcao == "0":
            pedido.clear()
            promo_usada = False
            print("A encerrar a aplicação. Até à próxima!")
            break
        else:
            print("Opção inválida! Tente novamente.")

def menu_ementa():
    while True:
        print("--- Ementa ---")
        print("1 - Ver Ementa Completa")
        print("2 - Ver Entradas")
        print("3 - Ver Pratos Principais")
        print("4 - Ver Sobremesas")
        print("5 - Ver Bebidas")
        print("0 - Voltar")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            mostrar_ementa(ementa)
            opcoes_ementa()
        elif opcao == "2":
            mostrar_ementa(ementa, "entrada")
            opcoes_ementa()
        elif opcao == "3":
            mostrar_ementa(ementa, "prato")
            opcoes_ementa()
        elif opcao == "4":
            mostrar_ementa(ementa, "sobremesa")
            opcoes_ementa()
        elif opcao == "5":
            mostrar_ementa(ementa, "bebida")
            opcoes_ementa()
        elif opcao == "0":
            print("A voltar ao menu principal...")
            break
        else:
            print("Opção inválida! Tente novamente.")

def menu_promo():
    while True:
        print("--- Promoções ---")
        print("1 - Café grátis (Entrada + Prato + Sobremesa)")
        print("2 - Leve 2 sobremesas iguais e pague 1")
        print("0 - Voltar")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            print("acao: iniciar promo café gratis...")
            # mostrar entradas e pedir para escolher uma, mostrar prato e escolher 1 e sobremesa e escolher 1
        elif opcao == "2":
            print("acao: iniciar promo sobremesa..")
            # mostrar sobresemas e escolher 1
        elif opcao == "0":
            print("A voltar ao menu principal...")
            break
        else:
            print("Opção inválida! Tente novamente.")

def ver_pedido():
    while True:
        print("--- Pedido ---")
        # print de todos os produtos no pedido
        print("0 - Voltar e continuar a comprar")
        # se houver produtos no pedido:
        print("1 - Retirar produto")
        print("2 - Eliminar pedido")
        print("3 - Prosseguir para pagamento")
        if verificar_promo_entrada(subtotal, promo_usada):
            print("4 - Como o seu pedido é superior a 30€, tem uma entrada grátis, escolha esta opção para usufruir desta promoção")

        opcao = input("Escolha uma opção: ")

        if opcao == "0":
            print("A voltar ao menu principal...")
            break
        elif opcao == "1":
            # pedimos o código do produto que querem retirar
            print("acao: Retirar produto do pedido...")
        elif opcao == "2":
            print("acao: Eliminar pedido...")
        elif opcao == "3":
            print("acao: emitir fatura e concluir pedido")
        elif opcao == "4":
            codigo = menu_promo_entrada(ementa)

            if codigo is not None:
                print("Oferta adicionada ao carrinho.")
        else:
            print("Opção inválida! Tente novamente.")

def opcoes_ementa():
    while True:
        print("--- Opções ---")
        print("1 - Adicionar produto ao pedido")
        print("0 - Voltar")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            codigo = input("Introduza o código do produto: ")
            print("1 'nome do produto' adicionado ao pedido")
            qtd_texto = input("Introduza a quantidade: ").strip()
            if qtd_texto.isdigit():
                adicionar_pedido(codigo, int(qtd_texto), ementa, pedido)
            else:
                print("Quantidade inválida!")
        elif opcao == "0":
            break
        else:
            print("Opção inválida! Tente novamente.")

def menu_promo_entrada():
    while True:
        print("--- Escolha uma entrada grátis ---")
        mostrar_ementa(ementa, "entrada")
        print("0 - voltar ao carrinho")

        codigo = input("Introduza o codigo da entrada: ")

        if codigo == "0":
            print("A voltar ao carrinho...")
            return None

        if codigo in ementa and ementa[codigo]["categoria"].lower() == "entrada":
            # adicionar ao carrinho
            return codigo

        print("Código inválido! Escolha uma entrada disponível")


def main():
    menu_principal()


if __name__ == "__main__":
    main()

