from pathlib import Path
BASE_Dir = Path(__file__).resolve().parent

def ler_ementa(fname, lst):
    filepath = BASE_Dir / fname
    with open(filepath) as file:
        file.readline()
        i = 1 
        for line in file:
            line_split = line.split(",") # todo bien hasta aquí. Solo ver como quitar el slash n al final
            

ementa = dict
ler_ementa("ementa.txt",ementa)