# Análisis de Grafo de Wikipedia

## Descripción

Este proyecto carga y analiza un grafo de Wikipedia con más de 1.7 millones de artículos.
Se usan algoritmos de teoría de grafos para estudiar:

- Grado de entrada y salida de los artículos
- Caminos más cortos entre artículos
- PageRank para encontrar la importancia de los nodos
- Análisis por categorías
- Reportes en texto y tablas simples

## Ejecución

1. Abrir PowerShell o terminal
2. Ir a la carpeta del proyecto:
   ```powershell
   cd "c:\Users\amean\OneDrive - alumnos.ucn.cl\Escritorio\template"
   ```
3. Ejecutar:
   ```powershell
   python src/main.py
   ```

## Menú disponible

Al ejecutar el programa, se muestra un menú con estas opciones:

1. Generar reporte básico
2. Buscar ruta más corta entre dos artículos
3. Generar reportes avanzados
4. Salir

## Qué hace cada opción

- **Reporte básico**: imprime el resumen del grafo y escribe `results/reporte_basico.txt`
- **Ruta más corta**: pide dos artículos y usa BFS para encontrar el camino
- **Reportes avanzados**: genera PageRank, análisis de grados, categorías y tablas

## Archivos importantes

- `src/main.py`: programa principal
- `src/loaders/cargador_wikipedia.py`: carga datos desde `dataset/`
- `src/modelos/articulo.py`: clase ArticuloWikipedia
- `src/modelos/grafo.py`: clase GrafoWikipedia y algoritmos
- `src/utilidades/reporte_basico.py`: reporte simple
- `src/utilidades/analisis_avanzado.py`: reportes completos
- `src/utilidades/generador_graficos.py`: gráficos ASCII y tablas
- `README.md`: este archivo
- `INFORME.txt`: informe técnico
- `DIAGRAMA_CLASES.txt`: diagrama de clases textual
- `INSTRUCCIONES.txt`: guía de uso paso a paso

## Notas sobre GitHub

El repositorio ya está subido a:

https://github.com/amelievalderrama-oss/template

La carpeta `results/` y los archivos del dataset están en `.gitignore`,
por lo que no se suben automáticamente los datos grandes ni los reportes.

## Recomendación

- Si quieres usar el proyecto, ejecuta `python src/main.py`
- Si buscas el camino más corto, escribe el nombre exacto del artículo
- Si quieres ver resultados completos, abre los archivos en `results/`

## Contacto

Proyecto realizado por Amelie Valderrama.

  1. United States
     ↓
  2. France
```

## Archivos de Resultados

Los reportes se guardan en la carpeta `results/`:

- `reporte_basico.txt`: Resumen general del grafo
- `pagerank_ranking.csv`: Top 50 artículos por PageRank (formato CSV)
- `pagerank_ranking.txt`: Top 50 artículos por PageRank (formato texto)
- `analisis_grados.txt`: Análisis de distribución de grados
- `analisis_categorias.txt`: Top 30 categorías
- `grafico_distribucion_grados.txt`: Gráfico ASCII de distribución
- `tabla_top_articulos.txt`: Tabla formateada de tops
- `estadisticas_generales.txt`: Estadísticas del grafo

## Algoritmos Implementados

### BFS (Breadth-First Search)
Recorrido en amplitud desde un nodo. Útil para encontrar caminos más cortos en grafos sin pesos.

### DFS (Depth-First Search)
Recorrido en profundidad desde un nodo. Explora lo más profundo posible antes de retroceder.

### PageRank
Algoritmo que calcula la importancia de cada nodo en función de cuántos enlaces apuntan hacia él y la importancia de esos nodos. 

Fórmula simplificada:
```
PR(A) = (1-d)/N + d * Σ(PR(T)/C(T))
```

Donde:
- d: factor de amortiguación (por defecto 0.85)
- N: cantidad total de nodos
- T: nodos que enlazan a A
- C(T): cantidad de enlaces que salen de T

## Conceptos de Teoría de Grafos

### Grado de Entrada
Cantidad de aristas que llegan a un nodo. En Wikipedia representa cuántos artículos enlazan a este.

### Grado de Salida
Cantidad de aristas que salen de un nodo. En Wikipedia representa cuántos artículos enlaza este.

### Camino Más Corto
La secuencia de nodos con la menor cantidad de aristas que conecta dos nodos.

## Observaciones y Resultados

- El grafo de Wikipedia es altamente conectado
- Existen "hubs" (artículos muy enlazados) como "United States", "France"
- La distribución de grados sigue una ley de potencia (scale-free network)
- Muchos artículos tienen grado 0 (artículos sin categoría asignada)
- El PageRank identifica artículos muy referenciados que actúan como puntos centrales

## Limitaciones

- El cálculo del PageRank con 1.7M de nodos toma tiempo
- Solo busca caminos simples, no garantiza ser el absolutamente más corto en todos los casos
- No incluye análisis de componentes conectadas por limitaciones de complejidad

## Autor

Estudiante de Programación Científica

## Notas

Este código fue escrito con el objetivo de aprender sobre:
- Estructuras de datos (grafos, diccionarios)
- Algoritmos de recorrido (BFS, DFS)
- Programación orientada a objetos básica
- Análisis de datos
- Exportación de resultados

## Referencias

- Wikipedia: https://www.wikipedia.org/
- PageRank: https://es.wikipedia.org/wiki/PageRank
- Teoría de grafos: https://es.wikipedia.org/wiki/Teor%C3%ADa_de_grafos
