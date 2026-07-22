# main.py
import sys
from datos import LOCALIDADES, RECURSOS_MAXIMOS
from greedy import resolver_greedy
from backtracking import resolver_backtracking

def mostrar_elementos():
    # Requerimiento: Mostrar todas las localidades disponibles
    print("\n=== LOCALIDADES DISPONIBLES ===")
    print(f"{'ID':<5} | {'Localidad':<20} | {'Recursos Necesarios':<20} | {'Familias Beneficiadas':<22} | {'Prioridad':<10}")
    print("-" * 85)
    for loc in LOCALIDADES:
        print(f"{loc['id']:<5} | {loc['nombre']:<20} | {loc['recursos']:<20} | {loc['familias']:<22} | {loc['prioridad']:<10}")

def mostrar_resultado_estrategia(nombre_estrategia, seleccionadas, recursos_usados, familias_totales):
    print(f"\n--- [RESULTADOS ESTRATEGIA {nombre_estrategia.upper()}] ---")
    
    # Requerimiento literal: Mostrar las localidades seleccionadas
    print("Localidades seleccionadas:")
    print(f"  {', '.join([loc['id'] + ' (' + loc['nombre'] + ')' for loc in seleccionadas])}")
    
    # Requerimiento literal: Mostrar recursos utilizados y familias beneficiadas
    print(f"Recursos utilizados: {recursos_usados} / {RECURSOS_MAXIMOS} unidades.")
    print(f"Familias beneficiadas: {familias_totales}")

def comparar_resultados():
    # Requerimiento literal: Comparar ambos resultados
    g_sel, g_rec, g_fam = resolver_greedy()
    b_sel, b_rec, b_fam = resolver_backtracking()
    
    ids_greedy = str([l['id'] for l in g_sel])
    ids_backtracking = str([l['id'] for l in b_sel])
    
    print("\n=== COMPARACIÓN DE RESULTADOS ===")
    print(f"{'Métrica':<35} | {'Algoritmo Greedy':<20} | {'Algoritmo Backtracking':<25}")
    print("-" * 88)
    print(f"{'Familias Beneficiadas (Total)':<35} | {g_fam:<20} | {b_fam:<25}")
    print(f"{'Recursos Utilizados':<35} | {f'{g_rec}/{RECURSOS_MAXIMOS}':<20} | {f'{b_rec}/{RECURSOS_MAXIMOS}':<25}")
    print(f"{'Lista de IDs Atendidos':<35} | {ids_greedy:<20} | {ids_backtracking:<25}")

def mostrar_complejidad():
    print("\n=== ANÁLISIS DE COMPLEJIDAD ===")
    print("1. Algoritmo Greedy:")
    print("   - Temporal: O(N log N) por el ordenamiento inicial de los ratios.")
    print("   - Espacial: O(N) para alojar el clon con los cálculos de ratio.")
    print("\n2. Algoritmo Backtracking:")
    print("   - Temporal: O(2^N) debido a la exploración exhaustiva combinatoria.")
    print("   - Espacial: O(N) por la pila de llamadas recursivas en el sistema.")

def menu():
    while True:
        print("\n================ MENÚ DE CONTROL ================")
        print("1. Mostrar elementos disponibles")
        print("2. Mostrar presupuesto o recurso disponible")
        print("3. Ejecutar estrategia Greedy")
        print("4. Ejecutar estrategia Backtracking")
        print("5. Comparar resultados")
        print("6. Mostrar análisis de complejidad")
        print("7. Salir")
        print("=================================================")
        
        opcion = input("Seleccione una opción (1-7): ").strip()
        
        if opcion == "1":
            mostrar_elementos()
        elif opcion == "2":
            # Requerimiento: Mostrar los recursos disponibles
            print(f"\nRecursos totales disponibles: {RECURSOS_MAXIMOS} unidades de ayuda.")
        elif opcion == "3":
            # Requerimiento: Ejecutar una estrategia Greedy y desplegar sus salidas requeridas
            sel, rec, fam = resolver_greedy()
            mostrar_resultado_estrategia("Greedy", sel, rec, fam)
        elif opcion == "4":
            # Requerimiento: Ejecutar una estrategia Backtracking y desplegar sus salidas requeridas
            sel, rec, fam = resolver_backtracking()
            mostrar_resultado_estrategia("Backtracking", sel, rec, fam)
        elif opcion == "5":
            comparar_resultados()
        elif opcion == "6":
            mostrar_complejidad()
        elif opcion == "7":
            print("\nSaliendo del sistema...")
            sys.exit()
        else:
            print("\n[Error] Opción no válida. Intente nuevamente.")

if __name__ == "__main__":
    menu()