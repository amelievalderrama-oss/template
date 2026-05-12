from loaders.cargador_wikipedia import CargadorWikipedia
from utilidades.reporte_basico import ReporteBasicoWikipedia
from utilidades.analisis_avanzado import AnalisisAvanzado


def mostrar_menu():
    print("\n" + "="*60)
    print("ANÁLISIS DE GRAFO DE WIKIPEDIA")
    print("="*60)
    print("1. Generar reporte básico")
    print("2. Buscar ruta más corta entre dos artículos")
    print("3. Generar reportes avanzados (PageRank, análisis, categorías)")
    print("4. Salir")
    print("="*60)
    return input("Selecciona una opción (1-4): ").strip()


def buscar_ruta_mas_corta(grafo):
    print("\n--- Búsqueda de Ruta Más Corta ---")
    print(f"El grafo contiene {grafo.cantidad_articulos()} artículos\n")
    
    # Crear índice de búsqueda por nombre
    indice_nombres = {}
    for id_art, articulo in grafo.articulos.items():
        nombre_lower = articulo.nombre.lower()
        indice_nombres[nombre_lower] = id_art
    
    # Buscar artículo origen
    while True:
        nombre_origen = input("Ingresa el nombre del artículo de origen: ").strip()
        if nombre_origen.lower() in indice_nombres:
            id_origen = indice_nombres[nombre_origen.lower()]
            print(f"✓ Encontrado: {grafo.articulos[id_origen].nombre}")
            break
        else:
            print("✗ Artículo no encontrado. Intenta de nuevo.\n")
    
    # Buscar artículo destino
    while True:
        nombre_destino = input("Ingresa el nombre del artículo de destino: ").strip()
        if nombre_destino.lower() in indice_nombres:
            id_destino = indice_nombres[nombre_destino.lower()]
            print(f"✓ Encontrado: {grafo.articulos[id_destino].nombre}")
            break
        else:
            print("✗ Artículo no encontrado. Intenta de nuevo.\n")
    
    # Buscar ruta
    print("\nBuscando ruta más corta...")
    distancia, camino = grafo.obtener_camino_con_nombres(id_origen, id_destino)
    
    if camino:
        print(f"\n✓ Ruta encontrada (distancia: {distancia} enlace(s))")
        print("\nRecorrido:")
        for i, articulo in enumerate(camino, 1):
            if i < len(camino):
                print(f"  {i}. {articulo}")
                print("     ↓")
            else:
                print(f"  {i}. {articulo}")
    else:
        print(f"\n✗ No hay ruta entre '{grafo.articulos[id_origen].nombre}' y '{grafo.articulos[id_destino].nombre}'")


def main():
    # Cargar datos
    print("Cargando grafo de Wikipedia...")
    cargador = CargadorWikipedia()
    grafo = cargador.cargar_grafo()
    print(f"✓ Grafo cargado: {grafo.cantidad_articulos()} artículos, {grafo.cantidad_enlaces()} enlaces\n")
    
    while True:
        opcion = mostrar_menu()
        
        if opcion == "1":
            print("\nGenerando reporte básico...")
            reporte = ReporteBasicoWikipedia()
            archivos_reporte = reporte.generar(grafo)
            reporte.imprimir_en_consola(grafo)
            print(f"\nArchivo generado: {archivos_reporte['texto']}")
            
        elif opcion == "2":
            buscar_ruta_mas_corta(grafo)
        
        elif opcion == "3":
            analisis = AnalisisAvanzado()
            archivos = analisis.generar_reporte_completo(grafo)
            
        elif opcion == "4":
            print("\n¡Hasta luego!")
            break
        else:
            print("Opción no válida. Intenta de nuevo.")


if __name__ == "__main__":
    main()
