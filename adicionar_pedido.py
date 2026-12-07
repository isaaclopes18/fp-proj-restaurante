import ler_ementa
ementa = ler_ementa.ementa
# Permitir que el utilizador añada al pedido mediante el código o nombre exacto
def adicionar_pedido():
    pedido = {}
    adicao_terminada = False
    while (adicao_terminada == False):
        Consulta = input(
            "Por favor, insira o que pretende fazer:\n"
            "1. Adicao\n"
            "2. Terminar adicao\n"
            "Metodo de insercao(1-2): "
        ).strip()
        match Consulta:
            case "1": pedido = adicao_codigo(pedido)
            case "2": return pedido
            case _:
                print("Erro. O carater inserido nao é valido. Por favor, volte a tentar.\n")

def adicao_codigo(pedido_arg):
    while True:
        codigoPedido = input("Por favor, insira o código da refreicao que deseja adicionar ao pedido:").strip().capitalize()
        if (codigoPedido in ementa): # tecnicamente con esta verificación basta
            StockRefreicao = ementa[codigoPedido]["quantidade"]
            if (codigoPedido in pedido_arg):
                quantidadePedidoAtual = pedido_arg[codigoPedido][3]
            else: 
                quantidadePedidoAtual = 0 # to avoid errors
            while True:
                quantidadeRefreicao = int(input("Insira quantas unidades desta refreicao deseja adicionar ao pedido"))
                if (quantidadeRefreicao + quantidadePedidoAtual <= StockRefreicao):
                    if(codigoPedido in pedido_arg):
                        pedido_arg[codigoPedido][3] += quantidadeRefreicao
                    else:
                        pedido_arg[codigoPedido] = [
                            ementa[codigoPedido]["nome"],
                            ementa[codigoPedido]["categoria"],
                            ementa[codigoPedido]["preco"],
                            quantidadeRefreicao
                        ]
                    return pedido_arg
                else: 
                    print("A quantidade pretendida de adicionar para a refreicao supera o stock atual. Por favor, tente de novo. ")
                    continue
        else:
            print("O código inserido nao é valido. Por favor, tente de novo.")
            continue 

