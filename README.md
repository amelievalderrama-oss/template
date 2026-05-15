# Análisis de Grafo de Wikipedia
> Wikipedia Link Network — SNAP · Programación Científica UCN 2026

Sistema en Python orientado a objetos para cargar, analizar y generar reportes detallados sobre la red de enlaces entre artículos de Wikipedia. Trabaja con ~1,8 millones de artículos y más de 28 millones de aristas dirigidas.

---

## Características

### Funcionalidades Principales

- **Carga de Dataset**: Importa artículos, enlaces y categorías desde archivos Matrix Market (`.mtx`)
- **Análisis Básico**: Estadísticas generales del grafo, grados de entrada/salida
- **Búsqueda de Caminos**: Encuentra la ruta más corta entre dos artículos usando BFS
- **Análisis Avanzado**:
  - Cálculo de PageRank
  - Distribución de grados
  - Análisis por categorías
  - Generación de gráficos ASCII

### Reportes Generados

- Reporte básico con estadísticas generales
- Ranking de PageRank exportado en CSV y TXT
- Análisis de distribución de grados de entrada/salida
- Agrupación y análisis por categorías
- Gráficos de distribución en ASCII
- Tablas de artículos más conectados

---

## Estructura del Proyecto

```
wiki-grafo/
├── dataset/
│   ├── wiki-topcats.mtx                  # Enlaces entre artículos
│   ├── wiki-topcats_Categories.mtx       # Categorías de artículos
│   ├── wiki-topcats_Category_names.txt   # Nombres de categorías
│   ├── wiki-topcats_pagenames.txt        # Nombres de artículos
│   └── README.md
├── results/                              # Resultados de análisis
└── src/
    ├── main.py                           # Programa principal
    ├── loaders/
    │   └── cargador_wikipedia.py
    ├── modelos/
    │   ├── articulo.py
    │   └── grafo.py
    └── utilidades/
        ├── reporte_basico.py
        ├── analisis_avanzado.py
        └── generador_graficos.py
```

---

## Requisitos

- Python 3.7 o superior
- Solo bibliotecas estándar de Python (sin dependencias externas)
- Dataset incluido en la carpeta `dataset/`

---

## Instalación

1. Clona el repositorio:
```bash
git clone <url-del-repositorio>
cd wiki-grafo
```

2. Verifica que tengas Python 3.7+:
```bash
python --version
```

3. El dataset ya está incluido en `dataset/`. No se requiere instalación adicional.

---

## Uso

### Ejecución Básica

```bash
cd src
python main.py
```

### Menú de Opciones

El programa presenta un menú interactivo con las siguientes opciones:

1. **Generar reporte básico** — estadísticas generales del grafo
2. **Buscar ruta más corta** — camino mínimo entre dos artículos (BFS)
3. **Generar reportes avanzados** — PageRank, grados, categorías y visualizaciones

### Ejemplos de Uso

**Reporte Básico**
Genera cantidad de artículos, total de enlaces y top artículos por grado de entrada y salida.

**Búsqueda de Ruta**
Ingresa el nombre de dos artículos y el sistema calcula la ruta más corta entre ellos mediante BFS.

**Análisis Avanzado**
Ejecuta PageRank sobre todos los artículos, analiza la distribución de grados, agrupa por categorías y genera visualizaciones ASCII.

---

## Dataset

El proyecto utiliza el dataset **Wikipedia Top Categories** (Wolfram77, 2021), disponible en Kaggle y derivado del Stanford Network Analysis Project (SNAP).

| Métrica | Valor |
|---|---|
| Artículos (nodos) | ~1.791.489 |
| Enlaces dirigidos (aristas) | ~28.511.807 |
| Formato | Matrix Market (.mtx) |

🔗 Fuente: https://www.kaggle.com/datasets/wolfram77/graphs-snap-wiki

---

## Resultados

Los análisis generan archivos en la carpeta `results/`:

| Archivo | Contenido |
|---|---|
| `reporte_basico.txt` | Estadísticas generales del grafo |
| `pagerank_ranking.csv / .txt` | Ranking completo de PageRank |
| `analisis_grados.txt` | Distribución de grados de entrada/salida |
| `analisis_categorias.txt` | Agrupación y análisis por categorías |
| `grafico_distribucion_grados.txt` | Histograma ASCII de distribución |
| `tabla_top_articulos.txt` | Top artículos más conectados |
| `estadisticas_generales.txt` | Resumen de métricas globales |

---

## Arquitectura

### Clases Principales

| Clase | Módulo | Responsabilidad |
|---|---|---|
| `CargadorWikipedia` | `loaders/` | Carga artículos, enlaces y categorías desde archivos `.mtx` |
| `GrafoWikipedia` | `modelos/` | Grafo dirigido con métodos de análisis (BFS, DFS, PageRank) |
| `ArticuloWikipedia` | `modelos/` | Modelo de datos para artículos individuales |
| `ReporteBasicoWikipedia` | `utilidades/` | Genera estadísticas y reportes básicos |
| `AnalisisAvanzado` | `utilidades/` | PageRank, distribución de grados, análisis por categorías |
| `GeneradorGraficos` | `utilidades/` | Crea visualizaciones ASCII y tablas formateadas |

### Algoritmos Implementados

- **BFS** — búsqueda de caminos mínimos entre artículos
- **DFS** — recorrido profundo del grafo
- **PageRank** — ranking iterativo de importancia de nodos (factor d=0.85)
- **Análisis de grados** — distribución de in-degree y out-degree

---

## Contribución

1. Haz fork del repositorio
2. Crea una rama: `git checkout -b feature/nueva-funcionalidad`
3. Implementa tus cambios con commits descriptivos
4. Envía un pull request describiendo los cambios realizados

---

*Programación Científica · Universidad Católica del Norte · 2026*
