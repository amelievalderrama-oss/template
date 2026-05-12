# Análisis de Grafo de Wikipedia

## Descripción

Este proyecto realiza un análisis completo de la red de artículos de Wikipedia. Se carga un conjunto de datos de más de 1.7 millones de artículos y sus conexiones (enlaces), permitiendo estudiar:

- Estructura del grafo (cantidad de nodos y aristas)
- Distribución de grados (entrada y salida)
- Artículos más importantes usando PageRank
- Relaciones entre artículos (búsqueda de caminos más cortos)
- Clasificación por categorías
- Análisis estadístico completo

## Estructura del Proyecto

```
template/
├── src/
│   ├── main.py                          # Menú principal interactivo
│   ├── loaders/
│   │   ├── __init__.py
│   │   └── cargador_wikipedia.py       # Carga datos del dataset
│   ├── modelos/
│   │   ├── __init__.py
│   │   ├── articulo.py                 # Clase ArticuloWikipedia
│   │   └── grafo.py                    # Clase GrafoWikipedia
│   └── utilidades/
│       ├── __init__.py
│       ├── reporte_basico.py           # Genera reportes básicos
│       ├── analisis_avanzado.py        # Análisis complejos
│       └── generador_graficos.py       # Genera gráficos y tablas
├── dataset/
│   ├── wiki-topcats_pagenames.txt      # Nombres de artículos
│   ├── wiki-topcats_Category_names.txt # Nombres de categorías
│   ├── wiki-topcats.mtx                # Matriz de enlaces
│   └── wiki-topcats_Categories.mtx     # Matriz de categorías
├── results/                             # Carpeta de resultados
└── README.md                            # Este archivo
```

## Clases Principales

### ArticuloWikipedia
Representa un artículo individual de Wikipedia.

**Atributos:**
- `id_articulo`: ID único del artículo
- `nombre`: Nombre del artículo
- `categorias`: Conjunto de categorías a las que pertenece
- `enlaces_salida`: IDs de artículos a los que enlaza
- `enlaces_entrada`: IDs de artículos que enlazan a este

**Métodos:**
- `grado_salida()`: Retorna cantidad de enlaces que salen
- `grado_entrada()`: Retorna cantidad de enlaces que entran

### GrafoWikipedia
Representa el grafo completo de Wikipedia.

**Atributos:**
- `articulos`: Diccionario de artículos (ID -> ArticuloWikipedia)

**Métodos principales:**
- `cargar_grafo()`: Carga los datos del dataset
- `obtener_articulo(id)`: Obtiene un artículo por ID
- `cantidad_articulos()`: Retorna el número total de artículos
- `cantidad_enlaces()`: Retorna el número total de enlaces
- `top_por_grado_entrada(cantidad)`: Retorna los N artículos con más enlaces de entrada
- `top_por_grado_salida(cantidad)`: Retorna los N artículos con más enlaces de salida
- `bfs(id_inicio)`: Recorrido en amplitud desde un artículo
- `dfs(id_inicio)`: Recorrido en profundidad desde un artículo
- `encontrar_camino_simple(id_origen, id_destino)`: Encuentra el camino más corto (BFS)
- `pagerank(iteraciones, damping)`: Calcula el ranking de importancia

## Instalación

### Requisitos
- Python 3.7+
- Sin dependencias externas (solo librerías estándar)

### Pasos
1. Clonar o descargar el repositorio
2. Navegar a la carpeta del proyecto
3. Ejecutar: `python src/main.py`

## Uso

### Menú Principal

Al ejecutar el programa, verás un menú con 4 opciones:

```
1. Generar reporte básico
   - Muestra estadísticas generales del grafo
   - Top 10 artículos por grado de entrada
   - Top 10 artículos por grado de salida
   - Exporta resultados a archivo

2. Buscar ruta más corta entre dos artículos
   - Ingresa dos nombres de artículos
   - El programa encuentra el camino más corto usando BFS
   - Muestra la secuencia de artículos

3. Generar reportes avanzados
   - PageRank (ranking de importancia)
   - Análisis de distribución de grados
   - Análisis de categorías
   - Gráficos y tablas estadísticas

4. Salir
```

### Ejemplo de búsqueda de camino más corto

```
Ingresa el nombre del artículo de origen: United States
Ingresa el nombre del artículo de destino: France

Ruta encontrada (distancia: 2 enlace(s))
Recorrido:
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
