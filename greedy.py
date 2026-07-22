# greedy.py
from datos import LOCALIDADES, RECURSOS_MAXIMOS

def resolver_greedy():
    # Clonamos la estructura para calcular la relación familias / recursos necesarios
    localidades_con_ratio = []
    for loc in LOCALIDADES:
        nueva_loc = loc.copy()
        # Criterio: familias beneficiadas / recursos necesarios
        nueva_loc["ratio"] = nueva_loc["familias"] / nueva_loc["recursos"]
        localidades_con_ratio.append(nueva_loc)
        
    # Ordenamos de mayor a menor según el ratio de eficiencia voraz O(N log N)
    localidades_ordenadas = sorted(
        localidades_con_ratio, 
        key=lambda x: x["ratio"], 
        reverse=True
    )
    
    seleccionadas = []
    recursos_utilizados = 0
    familias_totales = 0
    
    # Selección paso a paso tomando los mejores elementos
    for loc in localidades_ordenadas:
        if recursos_utilizados + loc["recursos"] <= RECURSOS_MAXIMOS:
            seleccionadas.append(loc)
            recursos_utilizados += loc["recursos"]
            familias_totales += loc["familias"]
            
    return seleccionadas, recursos_utilizados, familias_totales