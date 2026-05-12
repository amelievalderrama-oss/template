from pathlib import Path

from modelos.grafo import GrafoWikipedia


class CargadorWikipedia:
    """Carga desde el dataset los datos necesarios para construir el grafo."""

    def __init__(self, ruta_dataset=None):
        if ruta_dataset is None:
            self.ruta_dataset = Path(__file__).resolve().parent.parent.parent / "dataset"
        else:
            self.ruta_dataset = Path(ruta_dataset)

    def cargar_nombres_articulos(self):
        ruta = self.ruta_dataset / "wiki-topcats_pagenames.txt"
        nombres = {}

        with open(ruta, "r", encoding="utf-8") as archivo:
            for indice, linea in enumerate(archivo, start=1):
                nombres[indice] = linea.strip()

        return nombres

    def cargar_nombres_categorias(self):
        ruta = self.ruta_dataset / "wiki-topcats_Category_names.txt"
        categorias = {}

        with open(ruta, "r", encoding="utf-8") as archivo:
            for indice, linea in enumerate(archivo, start=1):
                categorias[indice] = linea.strip()

        return categorias

    def _leer_matriz_market(self, ruta_archivo):
        with open(ruta_archivo, "r", encoding="utf-8") as archivo:
            for linea in archivo:
                linea = linea.strip()

                if not linea or linea.startswith("%"):
                    continue

                partes = linea.split()

                if len(partes) == 3:
                    continue

                if len(partes) >= 2:
                    fila = int(partes[0])
                    columna = int(partes[1])
                    yield fila, columna

    def cargar_grafo(self):
        grafo = GrafoWikipedia()

        # Cargar nombres de artículos y categorías
        nombres_articulos = self.cargar_nombres_articulos()
        nombres_categorias = self.cargar_nombres_categorias()
        
        # Agregar artículos al grafo
        for id_articulo, nombre in nombres_articulos.items():
            grafo.agregar_articulo(id_articulo, nombre)
        
        # Cargar enlaces del archivo wiki-topcats.mtx
        ruta_enlaces = self.ruta_dataset / "wiki-topcats.mtx"
        for fila, columna in self._leer_matriz_market(ruta_enlaces):
            if fila in grafo.articulos and columna in grafo.articulos:
                grafo.agregar_enlace(fila, columna)
        
        # Cargar categorías del archivo wiki-topcats_Categories.mtx
        ruta_categorias = self.ruta_dataset / "wiki-topcats_Categories.mtx"
        for id_articulo, id_categoria in self._leer_matriz_market(ruta_categorias):
            if id_articulo in grafo.articulos and id_categoria in nombres_categorias:
                grafo.articulos[id_articulo].agregar_categoria(nombres_categorias[id_categoria])

        return grafo
