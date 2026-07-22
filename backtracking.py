# backtracking.py
from datos import LOCALIDADES, RECURSOS_MAXIMOS

def resolver_backtracking():
    mejor_combinacion = []
    mejor_familias = 0
    mejor_recursos = 0
    
    def buscar(indice, actuales, recursos_acum, familias_acum):
        nonlocal mejor_combinacion, mejor_familias, mejor_recursos
        
        # Caso base: evaluamos si la combinación actual supera el récord global
        if indice == len(LOCALIDADES):
            if familias_acum > mejor_familias:
                mejor_familias = familias_acum
                mejor_combinacion = list(actuales)
                mejor_recursos = recursos_acum
            return

        loc = LOCALIDADES[indice]
        
        # Opción 1: Incluir la localidad (si respeta la restricción presupuestaria)
        if recursos_acum + loc["recursos"] <= RECURSOS_MAXIMOS:
            actuales.append(loc)
            buscar(indice + 1, actuales, recursos_acum + loc["recursos"], familias_acum + loc["familias"])
            actuales.pop() # Backtrack fundamental
            
        # Opción 2: Excluir la localidad del subconjunto evaluado
        buscar(indice + 1, actuales, recursos_acum, familias_acum)

    buscar(0, [], 0, 0)
    return mejor_combinacion, mejor_recursos, mejor_familias