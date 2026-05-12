from collections import deque

from modelos.articulo import ArticuloWikipedia


class GrafoWikipedia:
    """Representa un grafo dirigido de articulos de Wikipedia y sus enlaces."""

    def __init__(self):
        self.articulos = {}

    def agregar_articulo(self, id_articulo, nombre):
        art = ArticuloWikipedia(id_articulo, nombre)
        self.articulos[id_articulo] = art

    def obtener_articulo(self, id_articulo): #Devuelve un Articulo (nodo)
        return self.articulos.get(id_articulo)

    def agregar_enlace(self, id_origen, id_destino):
        origen = self.obtener_articulo(id_origen)
        destino = self.obtener_articulo(id_destino)
        origen.agregar_enlace_salida(id_destino)
        destino.agregar_enlace_entrada(id_origen)

    def cantidad_articulos(self):
        return len(self.articulos)

    def cantidad_enlaces(self):
        total = 0
        for articulo in self.articulos.values():
            total += len(articulo.enlaces_salida)
        return total

    def top_por_grado_entrada(self, cantidad=10):
        lista = list(self.articulos.values())
        lista.sort(key=lambda art: art.grado_entrada(), reverse=True)
        return lista[:cantidad]

    def top_por_grado_salida(self, cantidad=10):
        lista = list(self.articulos.values())
        lista.sort(key=lambda art: art.grado_salida(), reverse=True)
        return lista[:cantidad]

    def resumen(self):
        return {
            "articulos": self.cantidad_articulos(),
            "enlaces": self.cantidad_enlaces(),
        }

    def bfs(self, id_inicio):
        """
        TODO:
        Implementar recorrido BFS.

        Sugerencia:
        - usar una cola (`deque`);
        - marcar visitados;
        - retornar el orden de visita.
        """
        if id_inicio not in self.articulos:
            return []

        visitados = set([id_inicio])
        cola = deque([id_inicio])
        recorrido = []

        while cola:
            actual = cola.popleft()
            recorrido.append(actual)

            for vecino in self.articulos[actual].enlaces_salida:
                if vecino not in visitados:
                    visitados.add(vecino)
                    cola.append(vecino)

        return recorrido

    def dfs(self, id_inicio):
        """
        TODO:
        Completar o reescribir este método usando una pila o recursión.
        """
        if id_inicio not in self.articulos:
            return []

        visitados = set()
        pila = [id_inicio]
        recorrido = []

        while pila:
            actual = pila.pop()

            if actual in visitados:
                continue

            visitados.add(actual)
            recorrido.append(actual)

            vecinos = list(self.articulos[actual].enlaces_salida)
            vecinos.reverse()

            for vecino in vecinos:
                if vecino not in visitados:
                    pila.append(vecino)

        return recorrido

    def encontrar_camino_simple(self, id_origen, id_destino):
        """
        Encuentra la ruta más corta entre dos artículos usando BFS.
        Retorna una lista de IDs del camino más corto.
        """
        if id_origen not in self.articulos or id_destino not in self.articulos:
            return []

        cola = deque([id_origen])
        padres = {id_origen: None}

        while cola:
            actual = cola.popleft()

            if actual == id_destino:
                break

            for vecino in self.articulos[actual].enlaces_salida:
                if vecino not in padres:
                    padres[vecino] = actual
                    cola.append(vecino)

        if id_destino not in padres:
            return []

        camino = []
        actual = id_destino

        while actual is not None:
            camino.append(actual)
            actual = padres[actual]

        camino.reverse()
        return camino
    
    def obtener_camino_con_nombres(self, id_origen, id_destino):
        """
        Encuentra la ruta más corta entre dos artículos y retorna los nombres.
        Retorna una tupla (distancia, lista_nombres).
        """
        camino_ids = self.encontrar_camino_simple(id_origen, id_destino)
        
        if not camino_ids:
            return None, []
        
        camino_nombres = [self.articulos[id_art].nombre for id_art in camino_ids]
        distancia = len(camino_ids) - 1
        
        return distancia, camino_nombres

    def pagerank(self, iteraciones=20, damping=0.85):
        """
        TODO:
        Este método puede servir como base para la versión final.
        Puede validarlo, modificarlo o reimplementarlo.
        """
        cantidad_nodos = self.cantidad_articulos()
        if cantidad_nodos == 0:
            return {}

        puntajes = {}
        valor_inicial = 1.0 / cantidad_nodos

        for id_articulo in self.articulos:
            puntajes[id_articulo] = valor_inicial

        for _ in range(iteraciones):
            nuevos_puntajes = {}

            for id_articulo in self.articulos:
                nuevos_puntajes[id_articulo] = (1.0 - damping) / cantidad_nodos

            for id_articulo, articulo in self.articulos.items():
                if articulo.grado_salida() == 0:
                    continue

                aporte = puntajes[id_articulo] / articulo.grado_salida()

                for vecino in articulo.enlaces_salida:
                    nuevos_puntajes[vecino] += aporte

            puntajes = nuevos_puntajes

        return puntajes
