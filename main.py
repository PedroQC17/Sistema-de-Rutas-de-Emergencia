"""
Script principal para ejecutar el sistema de rutas de emergencia.
"""

import sys
from pathlib import Path

# Agregar src al path
sys.path.insert(0, str(Path(__file__).parent / "src"))

from data_loader import DataLoader, obtener_hospitales_dict
from graph_builder import GraphBuilder
from algorithms import busqueda_bfs, busqueda_dijkstra, busqueda_a_star
from utils import calcular_metricas, imprimir_resultado, comparar_algoritmos_tabla
from visualization import RouteVisualizer
from config.settings import RAW_DATA_DIR, ESCENARIOS


def buscar_mejor_hospital(grafo, punto_inicio, hospitales, algoritmo='dijkstra'):
    """
    Encuentra el hospital más cercano usando el algoritmo especificado.
    
    Args:
        grafo: Grafo de red vial
        punto_inicio: Tupla (lat, lon)
        hospitales: Dict con información de hospitales
        algoritmo: 'bfs', 'dijkstra' o 'astar'
        
    Returns:
        Tuple (mejor_ruta, mejor_hospital, metricas)
    """
    builder = GraphBuilder()
    lat_inicio, lon_inicio = punto_inicio
    nodo_inicio = builder.obtener_nodo_mas_cercano(grafo, lat_inicio, lon_inicio)
    
    # Mapeo de algoritmos
    funciones_algo = {
        'bfs': busqueda_bfs,
        'dijkstra': busqueda_dijkstra,
        'astar': busqueda_a_star,
        'a*': busqueda_a_star
    }
    
    funcion_busqueda = funciones_algo.get(algoritmo.lower(), busqueda_dijkstra)
    
    mejor_ruta = None
    mejor_hospital = None
    mejor_valor = float('inf')
    mejores_metricas = None
    
    for nombre, info in hospitales.items():
        nodo_hospital = builder.obtener_nodo_mas_cercano(
            grafo, info['lat'], info['lon']
        )
        
        ruta, expandidos, tiempo = funcion_busqueda(grafo, nodo_inicio, nodo_hospital)
        
        if ruta:
            metricas = calcular_metricas(grafo, ruta, expandidos, tiempo)
            
            # Criterio: menor distancia
            if metricas['distancia_km'] < mejor_valor:
                mejor_valor = metricas['distancia_km']
                mejor_ruta = ruta
                mejor_hospital = nombre
                mejores_metricas = metricas
    
    return mejor_ruta, mejor_hospital, mejores_metricas


def comparar_todos_algoritmos(grafo, punto_inicio, hospitales):
    """
    Compara los tres algoritmos para un punto de emergencia.
    
    Args:
        grafo: Grafo de red vial
        punto_inicio: Tupla (lat, lon)
        hospitales: Dict con información de hospitales
        
    Returns:
        Dict con resultados de cada algoritmo
    """
    resultados = {
        'BFS': {'ruta': None, 'hospital': None, 'metricas': None},
        'Dijkstra': {'ruta': None, 'hospital': None, 'metricas': None},
        'A*': {'ruta': None, 'hospital': None, 'metricas': None}
    }
    
    for algo_nombre, algo_key in [('BFS', 'bfs'), ('Dijkstra', 'dijkstra'), ('A*', 'astar')]:
        ruta, hospital, metricas = buscar_mejor_hospital(
            grafo, punto_inicio, hospitales, algoritmo=algo_key
        )
        resultados[algo_nombre] = {
            'ruta': ruta,
            'hospital': hospital,
            'metricas': metricas
        }
    
    return resultados


def main():
    """Función principal."""
    print("=" * 80)
    print(" SISTEMA DE BÚSQUEDA DE RUTAS DE EMERGENCIA PARA AMBULANCIAS")
    print(" Lima Metropolitana - Comparativa BFS · Dijkstra · A*")
    print("=" * 80)
    
    # 1. Cargar datos de hospitales
    print("\n PASO 1: Cargando datos de hospitales")
    print("-" * 80)
    loader = DataLoader(data_dir=RAW_DATA_DIR)
    df_hospitales = loader.cargar_todos_distritos()
    hospitales = obtener_hospitales_dict(df_hospitales)
    
    # 2. Construir grafo (usando área reducida para pruebas rápidas)
    print("\n  PASO 2: Construyendo grafo de red vial")
    print("-" * 80)
    builder = GraphBuilder()
    
    # Usar el primer escenario
    escenario = ESCENARIOS['escenario_1']
    lat, lon = escenario['lat'], escenario['lon']
    
    grafo = builder.construir_grafo_punto(lat, lon, dist=3000)
    
    # 3. Ejecutar comparación
    print("\n PASO 3: Buscando rutas de emergencia")
    print("-" * 80)
    print(f"Escenario: {escenario['nombre']}")
    print(f"Ubicación: ({lat}, {lon})")
    print(f"Descripción: {escenario['descripcion']}\n")
    
    punto_inicio = (lat, lon)
    resultados = comparar_todos_algoritmos(grafo, punto_inicio, hospitales)
    
    # 4. Mostrar resultados
    print("\n PASO 4: Resultados")
    print("-" * 80)
    
    for algo, data in resultados.items():
        if data['metricas']:
            imprimir_resultado(algo, data['hospital'], data['metricas'])
    
    # Tabla comparativa
    print(comparar_algoritmos_tabla(resultados))
    
    # 5. Visualización
    print("\n PASO 5: Generando visualización...")
    print("-" * 80)
    
    visualizer = RouteVisualizer()
    
    # Mapa interactivo
    mapa = visualizer.crear_mapa_interactivo(
        grafo,
        punto_inicio,
        resultados,
        zoom_start=15
    )
    
    if mapa:
        output_path = Path(__file__).parent / "results" / "mapa_comparacion.html"
        visualizer.guardar_mapa(mapa, str(output_path))
    
    print("\n Proceso completado exitosamente")
    print("=" * 80)


if __name__ == "__main__":
    main()
