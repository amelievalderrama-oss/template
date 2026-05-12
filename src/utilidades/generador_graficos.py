from pathlib import Path


class GeneradorGraficos:
    """Genera gráficos simples para visualización de datos."""

    def __init__(self, carpeta_resultados=None):
        if carpeta_resultados is None:
            self.carpeta_resultados = Path(__file__).resolve().parent.parent.parent / "results"
        else:
            self.carpeta_resultados = Path(carpeta_resultados)

    def generar_grafico_distribucion_grados(self, grafo):
        """Genera un gráfico de distribución de grados (como texto ASCII)."""
        self.carpeta_resultados.mkdir(parents=True, exist_ok=True)
        
        # Calcular distribución
        grados_entrada = {}
        grados_salida = {}
        
        for articulo in grafo.articulos.values():
            g_e = articulo.grado_entrada()
            g_s = articulo.grado_salida()
            
            # Agrupar en rangos
            rango_e = (g_e // 100) * 100
            rango_s = (g_s // 100) * 100
            
            grados_entrada[rango_e] = grados_entrada.get(rango_e, 0) + 1
            grados_salida[rango_s] = grados_salida.get(rango_s, 0) + 1
        
        # Guardar distribución
        ruta_txt = self.carpeta_resultados / "grafico_distribucion_grados.txt"
        with open(ruta_txt, 'w', encoding='utf-8') as archivo:
            archivo.write("DISTRIBUCIÓN DE GRADOS (Gráfico ASCII)\n")
            archivo.write("=" * 80 + "\n\n")
            
            # Grado de entrada
            archivo.write("DISTRIBUCIÓN DE GRADO DE ENTRADA:\n")
            archivo.write("-" * 80 + "\n")
            
            grados_e_ordenados = sorted(grados_entrada.items())
            max_count = max([v for v in grados_entrada.values()])
            
            for rango, count in grados_e_ordenados[:20]:  # Top 20
                porcentaje = (count / max_count) * 50
                barra = "█" * int(porcentaje)
                archivo.write(f"{rango:5d}-{rango+99:5d}: {barra} ({count})\n")
            
            archivo.write("\n\nDISTRIBUCIÓN DE GRADO DE SALIDA:\n")
            archivo.write("-" * 80 + "\n")
            
            grados_s_ordenados = sorted(grados_salida.items())
            max_count = max([v for v in grados_salida.values()])
            
            for rango, count in grados_s_ordenados[:20]:  # Top 20
                porcentaje = (count / max_count) * 50
                barra = "█" * int(porcentaje)
                archivo.write(f"{rango:5d}-{rango+99:5d}: {barra} ({count})\n")
        
        return ruta_txt

    def generar_tabla_top_articulos(self, grafo):
        """Genera una tabla formateada con los top artículos."""
        self.carpeta_resultados.mkdir(parents=True, exist_ok=True)
        
        ruta_txt = self.carpeta_resultados / "tabla_top_articulos.txt"
        with open(ruta_txt, 'w', encoding='utf-8') as archivo:
            # Top por entrada
            archivo.write("TOP 30 ARTÍCULOS POR GRADO DE ENTRADA\n")
            archivo.write("=" * 100 + "\n")
            archivo.write(f"{'Pos':<4} {'Nombre':<60} {'Entrada':<10} {'Salida':<10}\n")
            archivo.write("-" * 100 + "\n")
            
            tops = grafo.top_por_grado_entrada(30)
            for pos, art in enumerate(tops, 1):
                nombre = art.nombre[:59] if len(art.nombre) > 59 else art.nombre
                archivo.write(f"{pos:<4} {nombre:<60} {art.grado_entrada():<10} {art.grado_salida():<10}\n")
            
            # Top por salida
            archivo.write("\n\nTOP 30 ARTÍCULOS POR GRADO DE SALIDA\n")
            archivo.write("=" * 100 + "\n")
            archivo.write(f"{'Pos':<4} {'Nombre':<60} {'Entrada':<10} {'Salida':<10}\n")
            archivo.write("-" * 100 + "\n")
            
            tops = grafo.top_por_grado_salida(30)
            for pos, art in enumerate(tops, 1):
                nombre = art.nombre[:59] if len(art.nombre) > 59 else art.nombre
                archivo.write(f"{pos:<4} {nombre:<60} {art.grado_entrada():<10} {art.grado_salida():<10}\n")
        
        return ruta_txt

    def generar_estadisticas_generales(self, grafo):
        """Genera un archivo con estadísticas generales del grafo."""
        self.carpeta_resultados.mkdir(parents=True, exist_ok=True)
        
        ruta_txt = self.carpeta_resultados / "estadisticas_generales.txt"
        with open(ruta_txt, 'w', encoding='utf-8') as archivo:
            archivo.write("ESTADÍSTICAS GENERALES DEL GRAFO\n")
            archivo.write("=" * 80 + "\n\n")
            
            # Información básica
            archivo.write("INFORMACIÓN BÁSICA:\n")
            archivo.write("-" * 80 + "\n")
            archivo.write(f"Cantidad de artículos (nodos): {grafo.cantidad_articulos()}\n")
            archivo.write(f"Cantidad de enlaces (aristas): {grafo.cantidad_enlaces()}\n")
            
            # Calcular densidad (aproximada)
            n_articulos = grafo.cantidad_articulos()
            max_enlaces = n_articulos * (n_articulos - 1)
            densidad = grafo.cantidad_enlaces() / max_enlaces if max_enlaces > 0 else 0
            archivo.write(f"Densidad del grafo: {densidad:.10f}\n\n")
            
            # Estadísticas de grados
            archivo.write("ESTADÍSTICAS DE GRADOS:\n")
            archivo.write("-" * 80 + "\n")
            
            grados_entrada = [a.grado_entrada() for a in grafo.articulos.values()]
            grados_salida = [a.grado_salida() for a in grafo.articulos.values()]
            
            archivo.write(f"Grado entrada - Mín: {min(grados_entrada)}, "
                         f"Máx: {max(grados_entrada)}, "
                         f"Promedio: {sum(grados_entrada)/len(grados_entrada):.2f}\n")
            archivo.write(f"Grado salida - Mín: {min(grados_salida)}, "
                         f"Máx: {max(grados_salida)}, "
                         f"Promedio: {sum(grados_salida)/len(grados_salida):.2f}\n\n")
            
            # Categorías
            categorias_set = set()
            for art in grafo.articulos.values():
                categorias_set.update(art.categorias)
            
            archivo.write(f"Total de categorías únicas: {len(categorias_set)}\n")
            
            # Artículos sin categoría
            sin_categoria = sum(1 for a in grafo.articulos.values() if len(a.categorias) == 0)
            archivo.write(f"Artículos sin categoría: {sin_categoria}\n")
            archivo.write(f"Artículos con categoría: {grafo.cantidad_articulos() - sin_categoria}\n")
        
        return ruta_txt
