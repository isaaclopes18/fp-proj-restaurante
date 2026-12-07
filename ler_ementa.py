import sys
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parent

def caminho_ficheiro(fname):
    filepath = Path(fname)
    if not filepath.is_absolute() and len(filepath.parts) == 1:
        filepath = BASE_DIR / filepath
    return filepath

def ler_ementa(fname, collection):
    with open(caminho_ficheiro(fname), encoding="utf-8") as file:
        file.readline()
        for line in file:
            line = line.strip("\n")
            if line.strip() == "":
                continue
            elementos_separados = line.split(",")
            collection[elementos_separados[0]] = {
                    "nome": elementos_separados[1], 
                    "categoria": elementos_separados[2], 
                    "preco": float(elementos_separados[3]), 
                    "quantidade": int(elementos_separados[4])
                    }

def guardar_ementa(fname, collection):
    try:
        with open(caminho_ficheiro(fname), "w", encoding="utf-8") as file:
            file.write("codigo,nome,categoria,preco,doses\n")
            for codigo, artigo in collection.items():
                file.write(f"{codigo},{artigo['nome']},{artigo['categoria']},{artigo['preco']:.2f},{artigo['quantidade']}\n")
        print("Doses disponíveis guardadas.")
    except OSError:
        print("Erro: não foi possível guardar o ficheiro.")

ementa = {} # aqui está a ementa guardada. É um diccionario anidado, entao para acceder aos elementos fazemos ementa[codigo]["qualidade"]. Sendo qualidade prato, categoria, preco, etc. Também poderia ser feito com ementa[codigo].get(qualidade)
if len(sys.argv) < 2:
    ficheiro = "ementa.txt"
else:
    ficheiro = sys.argv[1]

try:
    ler_ementa(ficheiro,ementa)
except OSError:
    print(f"Erro: não foi possível abrir o ficheiro '{ficheiro}'.")
    sys.exit(1)
except (ValueError, IndexError):
    print(f"Erro: o ficheiro '{ficheiro}' tem um formato inválido.")
    sys.exit(1)

# This could be done with a better OOP focus, like creating classes and object types, etc; which could help with the later hustle of accessing and modifying. But, I think it is simple enough for what is taught for now in the course. Aside, it would take some effort in learning how to make Python a more OOP focus language.