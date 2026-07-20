"""
Funciones utilitarias para el sistema de rutas de emergencia.
"""

import networkx as nx
from typing import Dict, Any


def calcular_metricas(
    grafo: nx.MultiDiGraph,
    ruta: list,
    nodos_expandidos: int,
    tiempo: float
) -> Dict[str, Any]:
    """
    Calcula métricas de una ruta encontrada.
    
    Args:
        grafo: Grafo de red vial
        ruta: Lista de nodos de la ruta
        nodos_expandidos: Cantidad de nodos explorados
        tiempo: Tiempo de ejecución en segundos
        
    Returns:
        Diccionario con métricas
    """
    if not ruta:
        return {
            'intersecciones': 0,
            'distancia_km': 0,
            'nodos_expandidos': nodos_expandidos,
            'tiempo_s': tiempo,
            'tiempo_estimado_min': 0
        }
    
    # Calcular distancia total
    distancia_m = 0.0
    for i in range(len(ruta) - 1):
        u, v = ruta[i], ruta[i + 1]
        edge_data = grafo[u][v]
        if isinstance(edge_data, dict):
            edge_data = list(edge_data.values())[0]
        distancia_m += edge_data.get('length', 0)
    
    distancia_km = distancia_m / 1000
    
    # Estimar tiempo (velocidad promedio 40 km/h en Lima)
    velocidad_kmh = 40
    tiempo_estimado_h = distancia_km / velocidad_kmh
    tiempo_estimado_min = tiempo_estimado_h * 60
    
    return {
        'intersecciones': len(ruta) - 1,
        'distancia_km': round(distancia_km, 2),
        'nodos_expandidos': nodos_expandidos,
        'tiempo_s': round(tiempo, 5),
        'tiempo_estimado_min': round(tiempo_estimado_min, 2)
    }


def imprimir_resultado(nombre_algo: str, hospital: str, metricas: Dict[str, Any]):
    """
    Imprime los resultados de un algoritmo de forma formateada.
    
    Args:
        nombre_algo: Nombre del algoritmo (BFS, Dijkstra, A*)
        hospital: Nombre del hospital destino
        metricas: Diccionario con métricas de la ruta
    """
    print(f"\n  [{nombre_algo}]")
    print(f"    Hospital         : {hospital}")
    print(f"    Intersecciones   : {metricas['intersecciones']}")
    print(f"    Distancia        : {metricas['distancia_km']} km")
    print(f"    Nodos expandidos : {metricas['nodos_expandidos']}")
    print(f"    Tiempo estimado  : {metricas['tiempo_estimado_min']:.2f} min")
    print(f"    Tiempo CPU       : {metricas['tiempo_s']:.5f} s")


def comparar_algoritmos_tabla(resultados: Dict[str, Dict[str, Any]]) -> str:
    """
    Genera una tabla comparativa de los algoritmos.
    
    Args:
        resultados: Diccionario con resultados de cada algoritmo
        
    Returns:
        String con la tabla formateada
    """
    tabla = "\n" + "=" * 80 + "\n"
    tabla += "  COMPARATIVA DE ALGORITMOS\n"
    tabla += "=" * 80 + "\n"
    tabla += f"{'Algoritmo':<12} {'Hospital':<35} {'Dist(km)':<10} {'Nodos':<8} {'Tiempo(s)'}\n"
    tabla += "-" * 80 + "\n"
    
    for algo, data in resultados.items():
        if data['ruta']:
            hospital_short = data['hospital'][:33] + "..." if len(data['hospital']) > 33 else data['hospital']
            metricas = data['metricas']
            tabla += f"{algo:<12} {hospital_short:<35} "
            tabla += f"{metricas['distancia_km']:<10.2f} "
            tabla += f"{metricas['nodos_expandidos']:<8} "
            tabla += f"{metricas['tiempo_s']:.5f}\n"
        else:
            tabla += f"{algo:<12} {'SIN RUTA':<35}\n"
    
    tabla += "=" * 80 + "\n"
    return tabla
