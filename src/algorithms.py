"""
Implementación de algoritmos de búsqueda de rutas.
BFS, Dijkstra y A*.
"""

import networkx as nx
import heapq
import time
from collections import deque
from typing import Tuple, Optional, List
import math


def busqueda_bfs(
    grafo: nx.MultiDiGraph,
    nodo_inicio: int,
    nodo_objetivo: int
) -> Tuple[Optional[List[int]], int, float]:
    """
    Realiza búsqueda BFS (Breadth First Search) en el grafo.
    
    BFS explora el grafo nivel por nivel, garantizando la ruta con
    el menor número de intersecciones.
    
    Args:
        grafo: Grafo de red vial
        nodo_inicio: Nodo de inicio
        nodo_objetivo: Nodo destino
        
    Returns:
        Tupla con (ruta, nodos_expandidos, tiempo_ejecucion)
        - ruta: Lista de nodos desde inicio a objetivo (None si no existe)
        - nodos_expandidos: Cantidad de nodos explorados
        - tiempo_ejecucion: Tiempo en segundos
    """
    tiempo_inicio = time.time()
    
    # Cola para recorrer nodos por niveles
    cola_nodos = deque([nodo_inicio])
    
    # Conjunto de nodos ya visitados
    visitados = {nodo_inicio}
    
    # Diccionario para reconstruir la ruta
    padre = {nodo_inicio: None}
    
    cantidad_expandidos = 0
    
    while cola_nodos:
        nodo_actual = cola_nodos.popleft()
        cantidad_expandidos += 1
        
        # ¿Llegamos al objetivo?
        if nodo_actual == nodo_objetivo:
            # Reconstruir ruta
            ruta = []
            temp = nodo_objetivo
            while temp is not None:
                ruta.append(temp)
                temp = padre[temp]
            ruta.reverse()
            
            return ruta, cantidad_expandidos, time.time() - tiempo_inicio
        
        # Explorar vecinos
        for vecino in grafo.successors(nodo_actual):
            if vecino not in visitados:
                visitados.add(vecino)
                padre[vecino] = nodo_actual
                cola_nodos.append(vecino)
    
    # No se encontró ruta
    return None, cantidad_expandidos, time.time() - tiempo_inicio


def busqueda_dijkstra(
    grafo: nx.MultiDiGraph,
    nodo_inicio: int,
    nodo_objetivo: int
) -> Tuple[Optional[List[int]], int, float]:
    """
    Algoritmo de Dijkstra para encontrar la ruta más corta.
    
    Dijkstra considera el peso de cada arista (distancia en metros)
    y selecciona siempre el nodo con menor costo acumulado.
    
    Args:
        grafo: Grafo de red vial
        nodo_inicio: Nodo de inicio
        nodo_objetivo: Nodo destino
        
    Returns:
        Tupla con (ruta, nodos_expandidos, tiempo_ejecucion)
    """
    tiempo_inicio = time.time()
    
    # Cola de prioridad: (costo_acumulado, nodo)
    heap = [(0, nodo_inicio)]
    
    # Costos mínimos conocidos
    costo = {nodo_inicio: 0}
    
    # Para reconstruir ruta
    padre = {nodo_inicio: None}
    
    visitados = set()
    cantidad_expandidos = 0
    
    while heap:
        costo_actual, nodo_actual = heapq.heappop(heap)
        
        if nodo_actual in visitados:
            continue
        
        visitados.add(nodo_actual)
        cantidad_expandidos += 1
        
        # ¿Llegamos al objetivo?
        if nodo_actual == nodo_objetivo:
            # Reconstruir ruta
            ruta = []
            temp = nodo_objetivo
            while temp is not None:
                ruta.append(temp)
                temp = padre[temp]
            ruta.reverse()
            
            return ruta, cantidad_expandidos, time.time() - tiempo_inicio
        
        # Explorar vecinos
        for vecino in grafo.successors(nodo_actual):
            if vecino in visitados:
                continue
            
            # Obtener peso de la arista
            edge_data = grafo[nodo_actual][vecino]
            if isinstance(edge_data, dict):
                edge_data = list(edge_data.values())[0]
            peso = edge_data.get('length', 1)
            
            nuevo_costo = costo_actual + peso
            
            # Actualizar si encontramos un camino mejor
            if vecino not in costo or nuevo_costo < costo[vecino]:
                costo[vecino] = nuevo_costo
                padre[vecino] = nodo_actual
                heapq.heappush(heap, (nuevo_costo, vecino))
    
    # No se encontró ruta
    return None, cantidad_expandidos, time.time() - tiempo_inicio


def busqueda_a_star(
    grafo: nx.MultiDiGraph,
    nodo_inicio: int,
    nodo_objetivo: int
) -> Tuple[Optional[List[int]], int, float]:
    """
    Algoritmo A* para búsqueda informada con heurística.
    
    A* combina el costo acumulado (g) con una heurística (h)
    que estima la distancia al objetivo usando distancia euclidiana.
    f(n) = g(n) + h(n)
    
    Args:
        grafo: Grafo de red vial
        nodo_inicio: Nodo de inicio
        nodo_objetivo: Nodo destino
        
    Returns:
        Tupla con (ruta, nodos_expandidos, tiempo_ejecucion)
    """
    tiempo_inicio = time.time()
    
    # Obtener coordenadas del objetivo para la heurística
    lat_obj = grafo.nodes[nodo_objetivo]['y']
    lon_obj = grafo.nodes[nodo_objetivo]['x']
    
    def heuristica(nodo: int) -> float:
        """Distancia euclidiana aproximada en metros."""
        lat = grafo.nodes[nodo]['y']
        lon = grafo.nodes[nodo]['x']
        
        # Aproximación: 1 grado ≈ 111km
        dx = (lon - lon_obj) * 111000 * math.cos(math.radians(lat))
        dy = (lat - lat_obj) * 111000
        
        return math.sqrt(dx*dx + dy*dy)
    
    # Cola de prioridad: (f, g, nodo)
    h_inicio = heuristica(nodo_inicio)
    heap = [(h_inicio, 0, nodo_inicio)]
    
    # Costos g(n)
    costo_g = {nodo_inicio: 0}
    
    # Para reconstruir ruta
    padre = {nodo_inicio: None}
    
    visitados = set()
    cantidad_expandidos = 0
    
    while heap:
        f_actual, g_actual, nodo_actual = heapq.heappop(heap)
        
        if nodo_actual in visitados:
            continue
        
        visitados.add(nodo_actual)
        cantidad_expandidos += 1
        
        # ¿Llegamos al objetivo?
        if nodo_actual == nodo_objetivo:
            # Reconstruir ruta
            ruta = []
            temp = nodo_objetivo
            while temp is not None:
                ruta.append(temp)
                temp = padre[temp]
            ruta.reverse()
            
            return ruta, cantidad_expandidos, time.time() - tiempo_inicio
        
        # Explorar vecinos
        for vecino in grafo.successors(nodo_actual):
            if vecino in visitados:
                continue
            
            # Obtener peso de la arista
            edge_data = grafo[nodo_actual][vecino]
            if isinstance(edge_data, dict):
                edge_data = list(edge_data.values())[0]
            peso = edge_data.get('length', 1)
            
            nuevo_g = g_actual + peso
            
            # Actualizar si encontramos un camino mejor
            if vecino not in costo_g or nuevo_g < costo_g[vecino]:
                costo_g[vecino] = nuevo_g
                h = heuristica(vecino)
                f = nuevo_g + h
                padre[vecino] = nodo_actual
                heapq.heappush(heap, (f, nuevo_g, vecino))
    
    # No se encontró ruta
    return None, cantidad_expandidos, time.time() - tiempo_inicio


def test_algoritmos():
    """
    Prueba unitaria para validar BFS, Dijkstra y A*.
    """
    print("🧪 Ejecutando pruebas de algoritmos...")
    
    # Crear grafo de prueba
    G_test = nx.MultiDiGraph()
    
    # Agregar nodos con coordenadas
    G_test.add_node(0, x=-77.0, y=-12.0)
    G_test.add_node(1, x=-77.01, y=-12.0)
    G_test.add_node(2, x=-77.0, y=-12.01)
    G_test.add_node(3, x=-77.01, y=-12.01)
    
    # Agregar aristas con pesos
    G_test.add_edge(0, 1, 0, length=10)
    G_test.add_edge(0, 2, 0, length=15)
    G_test.add_edge(1, 3, 0, length=50)
    G_test.add_edge(2, 3, 0, length=10)
    
    # Probar BFS
    ruta_bfs, exp_bfs, _ = busqueda_bfs(G_test, 0, 3)
    assert ruta_bfs[0] == 0
    assert ruta_bfs[-1] == 3
    print(f" BFS, Ruta: {ruta_bfs}")
    
    # Probar Dijkstra
    ruta_dij, exp_dij, _ = busqueda_dijkstra(G_test, 0, 3)
    dist_dij = sum(
        list(G_test[ruta_dij[i]][ruta_dij[i+1]].values())[0]['length']
        for i in range(len(ruta_dij) - 1)
    )
    assert ruta_dij == [0, 2, 3]
    assert dist_dij == 25
    print(f" Dijkstra, Ruta: {ruta_dij}, Distancia: {dist_dij}")
    
    # Probar A*
    ruta_a, exp_a, _ = busqueda_a_star(G_test, 0, 3)
    assert ruta_a == [0, 2, 3]
    print(f" A*, Ruta: {ruta_a}, Distancia: {dist_dij}")
    
    print(" Todas las pruebas pasaron correctamente\n")


if __name__ == "__main__":
    test_algoritmos()
