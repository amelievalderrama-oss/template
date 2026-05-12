from pathlib import Path
import csv
from utilidades.generador_graficos import GeneradorGraficos


class AnalisisAvanzado:
    """Realiza análisis más complejos del grafo de Wikipedia."""

    def __init__(self, carpeta_resultados=None):
        if carpeta_resultados is None:
            self.carpeta_resultados = Path(__file__).resolve().parent.parent.parent / "results"
        else:
            self.carpeta_resultados = Path(carpeta_resultados)

    def calcular_pagerank_mejorado(self, grafo, iteraciones=30, damping=0.85):
        """Calcula PageRank y retorna un diccionario con rankings."""
        puntajes = grafo.pagerank(iteraciones, damping)
        
        # Ordenar por puntaje
        ranking = sorted(puntajes.items(), key=lambda x: x[1], reverse=True)
        
        return ranking

    def exportar_pagerank(self, grafo, cantidad=50, iteraciones=30, damping=0.85):
        """Calcula PageRank y lo exporta a archivo CSV y TXT."""
        self.carpeta_resultados.mkdir(parents=True, exist_ok=True)
        
        print("Calculando PageRank (esto puede tomar un momento)...")
        ranking = self.calcular_pagerank_mejorado(grafo, iteraciones, damping)
        
        # Exportar a CSV
        ruta_csv = self.carpeta_resultados / "pagerank_ranking.csv"
        with open(ruta_csv, 'w', newline='', encoding='utf-8') as archivo:
            escritor = csv.writer(archivo)
            escritor.writerow(['Posicion', 'ID Articulo', 'Nombre', 'Puntaje PageRank'])
            
            for pos, (id_art, puntaje) in enumerate(ranking[:cantidad], 1):
                nombre = grafo.articulos[id_art].nombre
                escritor.writerow([pos, id_art, nombre, f'{puntaje:.10f}'])
        
        # Exportar a TXT
        ruta_txt = self.carpeta_resultados / "pagerank_ranking.txt"
        with open(ruta_txt, 'w', encoding='utf-8') as archivo:
            archivo.write("TOP ARTICULOS POR PAGERANK\n")
            archivo.write("=" * 80 + "\n\n")
            
            for pos, (id_art, puntaje) in enumerate(ranking[:cantidad], 1):
                articulo = grafo.articulos[id_art]
                archivo.write(f"{pos:2d}. {articulo.nombre}\n")
                archivo.write(f"    PageRank: {puntaje:.10f}\n")
                archivo.write(f"    ID: {id_art}\n")
                archivo.write(f"    Grado entrada: {articulo.grado_entrada()}\n")
                archivo.write(f"    Grado salida: {articulo.grado_salida()}\n\n")
        
        return ruta_csv, ruta_txt

    def analizar_distribucion_grados(self, grafo):
        """Analiza la distribución de grados del grafo."""
        distribucion_entrada = {}
        distribucion_salida = {}
        
        # Contar frecuencias de grados
        for articulo in grafo.articulos.values():
            grado_e = articulo.grado_entrada()
            grado_s = articulo.grado_salida()
            
            distribucion_entrada[grado_e] = distribucion_entrada.get(grado_e, 0) + 1
            distribucion_salida[grado_s] = distribucion_salida.get(grado_s, 0) + 1
        
        return distribucion_entrada, distribucion_salida

    def exportar_analisis_grados(self, grafo):
        """Exporta el análisis de distribución de grados."""
        self.carpeta_resultados.mkdir(parents=True, exist_ok=True)
        
        dist_entrada, dist_salida = self.analizar_distribucion_grados(grafo)
        
        # Exportar a TXT
        ruta_txt = self.carpeta_resultados / "analisis_grados.txt"
        with open(ruta_txt, 'w', encoding='utf-8') as archivo:
            archivo.write("ANÁLISIS DE DISTRIBUCIÓN DE GRADOS\n")
            archivo.write("=" * 80 + "\n\n")
            
            # Estadísticas generales
            grados_entrada = [a.grado_entrada() for a in grafo.articulos.values()]
            grados_salida = [a.grado_salida() for a in grafo.articulos.values()]
            
            archivo.write("ESTADÍSTICAS DE GRADO DE ENTRADA:\n")
            archivo.write(f"  Mínimo: {min(grados_entrada)}\n")
            archivo.write(f"  Máximo: {max(grados_entrada)}\n")
            archivo.write(f"  Promedio: {sum(grados_entrada) / len(grados_entrada):.2f}\n\n")
            
            archivo.write("ESTADÍSTICAS DE GRADO DE SALIDA:\n")
            archivo.write(f"  Mínimo: {min(grados_salida)}\n")
            archivo.write(f"  Máximo: {max(grados_salida)}\n")
            archivo.write(f"  Promedio: {sum(grados_salida) / len(grados_salida):.2f}\n\n")
            
            # Top 20 por grado entrada
            archivo.write("TOP 20 ARTÍCULOS POR GRADO DE ENTRADA:\n")
            archivo.write("-" * 80 + "\n")
            tops_entrada = grafo.top_por_grado_entrada(20)
            for pos, articulo in enumerate(tops_entrada, 1):
                archivo.write(f"{pos:2d}. {articulo.nombre}: {articulo.grado_entrada()} enlaces\n")
            
            archivo.write("\n\nTOP 20 ARTÍCULOS POR GRADO DE SALIDA:\n")
            archivo.write("-" * 80 + "\n")
            tops_salida = grafo.top_por_grado_salida(20)
            for pos, articulo in enumerate(tops_salida, 1):
                archivo.write(f"{pos:2d}. {articulo.nombre}: {articulo.grado_salida()} enlaces\n")
        
        return ruta_txt

    def analizar_por_categorias(self, grafo):
        """Analiza los artículos por categorías."""
        categorias = {}
        
        # Agrupar artículos por categoría
        for articulo in grafo.articulos.values():
            for categoria in articulo.categorias:
                if categoria not in categorias:
                    categorias[categoria] = []
                categorias[categoria].append(articulo)
        
        return categorias

    def exportar_analisis_categorias(self, grafo, cantidad=30):
        """Exporta análisis de artículos por categorías."""
        self.carpeta_resultados.mkdir(parents=True, exist_ok=True)
        
        categorias = self.analizar_por_categorias(grafo)
        
        # Ordenar categorías por cantidad de artículos
        categorias_ordenadas = sorted(
            categorias.items(),
            key=lambda x: len(x[1]),
            reverse=True
        )
        
        # Exportar a TXT
        ruta_txt = self.carpeta_resultados / "analisis_categorias.txt"
        with open(ruta_txt, 'w', encoding='utf-8') as archivo:
            archivo.write("ANÁLISIS POR CATEGORÍAS\n")
            archivo.write("=" * 80 + "\n\n")
            archivo.write(f"Total de categorías encontradas: {len(categorias)}\n\n")
            
            # Top 30 categorías con más artículos
            archivo.write("TOP 30 CATEGORÍAS (por cantidad de artículos):\n")
            archivo.write("-" * 80 + "\n")
            
            for pos, (categoria, articulos) in enumerate(categorias_ordenadas[:cantidad], 1):
                archivo.write(f"\n{pos}. {categoria}\n")
                archivo.write(f"   Artículos: {len(articulos)}\n")
                
                # Top 5 artículos de esta categoría por grado de entrada
                tops = sorted(articulos, key=lambda a: a.grado_entrada(), reverse=True)[:5]
                archivo.write(f"   Top 5 artículos:\n")
                for i, art in enumerate(tops, 1):
                    archivo.write(f"     {i}. {art.nombre} (grado entrada: {art.grado_entrada()})\n")
        
        return ruta_txt

    def generar_reporte_completo(self, grafo):
        """Genera todos los reportes de análisis."""
        print("\n" + "=" * 80)
        print("GENERANDO REPORTES AVANZADOS")
        print("=" * 80)
        
        # PageRank
        print("\n1. Exportando PageRank...")
        csv_pr, txt_pr = self.exportar_pagerank(grafo, cantidad=50)
        print(f"   ✓ PageRank exportado a:\n   - {csv_pr}\n   - {txt_pr}")
        
        # Análisis de grados
        print("\n2. Exportando análisis de grados...")
        txt_grados = self.exportar_analisis_grados(grafo)
        print(f"   ✓ Análisis de grados exportado a: {txt_grados}")
        
        # Análisis de categorías
        print("\n3. Exportando análisis de categorías...")
        txt_cat = self.exportar_analisis_categorias(grafo, cantidad=30)
        print(f"   ✓ Análisis de categorías exportado a: {txt_cat}")
        
        # Generar gráficos
        print("\n4. Generando gráficos...")
        generador = GeneradorGraficos(self.carpeta_resultados)
        txt_grafico = generador.generar_grafico_distribucion_grados(grafo)
        txt_tabla = generador.generar_tabla_top_articulos(grafo)
        txt_stats = generador.generar_estadisticas_generales(grafo)
        print(f"   ✓ Gráficos generados:\n   - {txt_grafico}\n   - {txt_tabla}\n   - {txt_stats}")
        
        print("\n" + "=" * 80)
        print("Todos los reportes han sido generados exitosamente.")
        print("=" * 80)
        
        return {
            'pagerank_csv': csv_pr,
            'pagerank_txt': txt_pr,
            'grados_txt': txt_grados,
            'categorias_txt': txt_cat,
            'grafico_txt': txt_grafico,
            'tabla_txt': txt_tabla,
            'stats_txt': txt_stats
        }
