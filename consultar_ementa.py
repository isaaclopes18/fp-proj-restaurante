import ler_ementa
import filtros_ementa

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
        match Consulta: # feito diretamente aqui pela simplicidade do caso
            case "1": # ajustar esto porque tiene que dar un return, no hacer un print
                Consulta_valida = True
                for codigo, items in ler_ementa.ementa.items():
                    print(f"codigo: {codigo}")
                    for item in items.values():
                        print(f" - {item}")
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
                filtros_ementa.filtro_categoria()
            case "2":
                escolha_valida = True
                filtros_ementa.filtro_preco()
            case "3":
                escolha_valida = True
                filtros_ementa.filtro_stock()
            case _:
                print(
                    "Erro. O carater inserido nao é valido. Por favor, volte a tentar.\n"
                )

consultar_ementa()
