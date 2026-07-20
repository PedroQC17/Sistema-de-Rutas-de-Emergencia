"""
Módulo para construcción y manejo de grafos de red vial.
"""

import osmnx as ox
import networkx as nx
from typing import Tuple, Optional
import pickle
from pathlib import Path


class GraphBuilder:
    """Construye y maneja grafos de red vial usando OSMnx."""
    
    def __init__(self):
        """Inicializa el constructor de grafos."""
        # Configuración de OSMnx
        ox.settings.log_console = False
        ox.settings.use_cache = True
        
    def construir_grafo_bbox(
        self, 
        north: float, 
        south: float, 
        east: float, 
        west: float,
        network_type: str = 'drive'
    ) -> nx.MultiDiGraph:
        """
        Construye un grafo de red vial desde bounding box.
        
        Args:
            north, south, east, west: Coordenadas del área
            network_type: Tipo de red ('drive', 'walk', etc.)
            
        Returns:
            Grafo de NetworkX con la red vial
        """
        print(f" Descargando red vial de OpenStreetMap...")
        print(f"   Área: N={north:.4f}, S={south:.4f}, E={east:.4f}, W={west:.4f}")
        
        G = ox.graph_from_bbox(
            north=north,
            south=south,
            east=east,
            west=west,
            network_type=network_type,
            simplify=True
        )
        
        print(f" Grafo construido: {len(G.nodes())} nodos, {len(G.edges())} aristas")
        return G
    
    def construir_grafo_punto(
        self,
        lat: float,
        lon: float,
        dist: int = 5000,
        network_type: str = 'drive'
    ) -> nx.MultiDiGraph:
        """
        Construye un grafo de red vial alrededor de un punto.
        
        Args:
            lat, lon: Coordenadas del centro
            dist: Distancia en metros desde el centro
            network_type: Tipo de red
            
        Returns:
            Grafo de NetworkX con la red vial
        """
        print(f" Descargando red vial de OpenStreetMap...")
        print(f"   Centro: ({lat:.4f}, {lon:.4f}), Radio: {dist}m")
        
        G = ox.graph_from_point(
            (lat, lon),
            dist=dist,
            network_type=network_type,
            simplify=True
        )
        
        print(f" Grafo construido: {len(G.nodes())} nodos, {len(G.edges())} aristas")
        return G
    
    def construir_grafo_distritos(
        self,
        distritos: list,
        network_type: str = 'drive'
    ) -> nx.MultiDiGraph:
        """
        Construye grafo para múltiples distritos de Lima.
        
        Args:
            distritos: Lista de nombres de distritos
            network_type: Tipo de red
            
        Returns:
            Grafo combinado de todos los distritos
        """
        print(f" Descargando red vial de {len(distritos)} distritos...")
        
        # Construir query para geocoder
        place_names = [f"{d}, Lima, Peru" for d in distritos]
        
        G = ox.graph_from_place(
            place_names,
            network_type=network_type,
            simplify=True
        )
        
        print(f" Grafo construido: {len(G.nodes())} nodos, {len(G.edges())} aristas")
        return G
    
    def obtener_nodo_mas_cercano(
        self,
        G: nx.MultiDiGraph,
        lat: float,
        lon: float
    ) -> int:
        """
        Encuentra el nodo del grafo más cercano a una coordenada.
        
        Args:
            G: Grafo de red vial
            lat, lon: Coordenadas del punto
            
        Returns:
            ID del nodo más cercano
        """
        return ox.nearest_nodes(G, lon, lat)
    
    def calcular_distancia_ruta(
        self,
        G: nx.MultiDiGraph,
        ruta: list
    ) -> float:
        """
        Calcula la distancia total de una ruta.
        
        Args:
            G: Grafo de red vial
            ruta: Lista de nodos que conforman la ruta
            
        Returns:
            Distancia total en metros
        """
        if not ruta or len(ruta) < 2:
            return 0.0
        
        distancia = 0.0
        for i in range(len(ruta) - 1):
            u, v = ruta[i], ruta[i + 1]
            # Obtener el edge más corto entre u y v
            edge_data = G[u][v]
            if isinstance(edge_data, dict):
                # Puede haber múltiples edges, tomar el primero
                edge_data = list(edge_data.values())[0]
            distancia += edge_data.get('length', 0)
        
        return distancia
    
    def guardar_grafo(self, G: nx.MultiDiGraph, filepath: str):
        """
        Guarda el grafo en disco.
        
        Args:
            G: Grafo a guardar
            filepath: Ruta del archivo
        """
        filepath = Path(filepath)
        filepath.parent.mkdir(parents=True, exist_ok=True)
        
        with open(filepath, 'wb') as f:
            pickle.dump(G, f)
        
        print(f" Grafo guardado en: {filepath}")
    
    def cargar_grafo(self, filepath: str) -> Optional[nx.MultiDiGraph]:
        """
        Carga un grafo desde disco.
        
        Args:
            filepath: Ruta del archivo
            
        Returns:
            Grafo cargado o None si no existe
        """
        filepath = Path(filepath)
        if not filepath.exists():
            print(f"  Archivo no encontrado: {filepath}")
            return None
        
        with open(filepath, 'rb') as f:
            G = pickle.load(f)
        
        print(f" Grafo cargado: {len(G.nodes())} nodos, {len(G.edges())} aristas")
        return G
