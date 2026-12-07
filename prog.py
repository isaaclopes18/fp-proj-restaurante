# GRUPO: P1N

# Desenvolvam o trabalho neste ficheiro.
# Podem criar outros ficheiros e importá-los aqui.

from menu import menu_principal
from ler_ementa import ementa, ficheiro, guardar_ementa


def main():
    try:
        menu_principal()
    except (KeyboardInterrupt, EOFError):
        print("\nPrograma interrompido.")
        guardar_ementa(ficheiro, ementa)


if __name__ == "__main__":
    main()