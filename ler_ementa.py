from pathlib import Path
BASE_Dir = Path(__file__).resolve().parent

def ler_ementa(fname, collection):
    filepath = BASE_Dir / fname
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
            
                
ementa = {} # aqui está a ementa guardada. É um diccionario anidado, entao para acceder aos elementos fazemos ementa[codigo][qualidade]. Sendo qualidade prato, categoria, preco, etc 
ler_ementa("ementa.txt",ementa)

# For debugging
#for codigo, items in ementa.items():
#    print(f"codigo: {codigo}")
#    for item in items:
#        print(f" - {item}")

# This could be done with a better OOP focus, like creating classes and object types, etc; which could help with the later hustle of accessing and modifying. But, I think it is simple enough for what is taught for now in the course. 