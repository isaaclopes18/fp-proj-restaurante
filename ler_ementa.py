import sys
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parent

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
                    "prato": elementos_separados[1], "categoria": elementos_separados[2], 
                    "preco": elementos_separados[3], "quantidade": elementos_separados[4]
                    }
            

if len(sys.argv) < 2:
    print("Ficheiro nao indicado. Erro")  

ementa = {} # aqui está a ementa guardada. É um diccionario anidado, entao para acceder aos elementos fazemos ementa[codigo][qualidade]. Sendo qualidade prato, categoria, preco, etc 
ficheiro = sys.argv[1]
ler_ementa(ficheiro,ementa)

# For debugging
#for codigo, items in ementa.items():
#    print(f"codigo: {codigo}")
#    for item in items:
#        print(f" - {item}")

# This could be done with a better OOP focus, like creating classes and object types, etc; which could help with the later hustle of accessing and modifying. But, I think it is simple enough for what is taught for now in the course. Aside, it would take some effort in learning how to make Python a more OOP focus language. 