# GRUPO: ...

# Desenvolvam o trabalho neste ficheiro.
# Podem criar outros ficheiros e importá-los aqui.

import sys

def menu_principal():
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
            print("acao: mostrar ementa completa...")
            opcoes_ementa()
        elif opcao == "2":
            print("acao: mostrar entradas...")
            opcoes_ementa()
        elif opcao == "3":
            print("acao: mostrar pratos principais...")
            opcoes_ementa()
        elif opcao == "4":
            print("acao: mostrar sobremesas...")
            opcoes_ementa()
        elif opcao == "5":
            print("acao: mostrar bebidas...")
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
        # se o produto for superior a 30€ e não tiverem usado outra promo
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
            # mostrar entradas e escolher 1
            print("acao: Aplicar promo...")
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

            # função adicionar ao pedido

        elif opcao == "0":
            break
        else:
            print("Opção inválida! Tente novamente.")

def main():
    menu_principal()


if __name__ == "__main__":
    main()

