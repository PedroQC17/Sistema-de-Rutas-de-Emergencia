"""
Módulo para visualización de rutas y resultados.
"""

import osmnx as ox
import networkx as nx
import matplotlib.pyplot as plt
from typing import Dict, Optional, List, Tuple
try:
    import folium
    FOLIUM_AVAILABLE = True
except ImportError:
    FOLIUM_AVAILABLE = False
    print("  folium no está instalado. Mapas interactivos no disponibles.")


class RouteVisualizer:
    """Visualiza rutas en mapas estáticos e interactivos."""
    
    def __init__(self):
        """Inicializa el visualizador."""
        self.colores_matplotlib = {
            'BFS': 'red',
            'Dijkstra': 'blue',
            'A*': 'green'
        }
        self.colores_folium = {
            'BFS': 'red',
            'Dijkstra': 'blue',
            'A*': 'green'
        }
    
    def plot_ruta_simple(
        self,
        grafo: nx.MultiDiGraph,
        ruta: List[int],
        titulo: str = "Ruta de Emergencia",
        color: str = 'red'
    ):
        """
        Visualiza una ruta sobre el grafo.
        
        Args:
            grafo: Grafo de red vial
            ruta: Lista de nodos
            titulo: Título del gráfico
            color: Color de la ruta
        """
        fig, ax = ox.plot_graph_route(
            grafo,
            ruta,
            route_color=color,
            route_linewidth=4,
            node_size=0,
            figsize=(12, 12),
            show=False,
            close=False
        )
        ax.set_title(titulo, fontsize=16, fontweight='bold')
        plt.tight_layout()
        plt.show()
    
    def plot_comparacion(
        self,
        grafo: nx.MultiDiGraph,
        resultados: Dict[str, Dict]
    ):
        """
        Visualiza múltiples rutas en el mismo mapa.
        
        Args:
            grafo: Grafo de red vial
            resultados: Dict con rutas de cada algoritmo
        """
        fig, ax = ox.plot_graph(
            grafo,
            node_size=0,
            edge_color='#CCCCCC',
            edge_linewidth=0.5,
            figsize=(15, 15),
            show=False,
            close=False
        )
        
        for algo, data in resultados.items():
            if data['ruta']:
                ruta = data['ruta']
                color = self.colores_matplotlib.get(algo, 'black')
                
                # Extraer coordenadas
                xs = [grafo.nodes[n]['x'] for n in ruta]
                ys = [grafo.nodes[n]['y'] for n in ruta]
                
                ax.plot(xs, ys, c=color, linewidth=3, alpha=0.7, label=algo)
        
        ax.set_title("Comparación de Algoritmos", fontsize=16, fontweight='bold')
        ax.legend(loc='upper right', fontsize=12)
        plt.tight_layout()
        plt.show()
    
    def crear_mapa_interactivo(
        self,
        grafo: nx.MultiDiGraph,
        punto_inicio: Tuple[float, float],
        resultados: Dict[str, Dict],
        zoom_start: int = 14
    ):
        """
        Crea un mapa interactivo con Folium.
        
        Args:
            grafo: Grafo de red vial
            punto_inicio: Tupla (lat, lon) del punto de inicio
            resultados: Dict con rutas de cada algoritmo
            zoom_start: Nivel de zoom inicial
            
        Returns:
            Objeto folium.Map
        """
        if not FOLIUM_AVAILABLE:
            print(" folium no está disponible")
            return None
        
        lat0, lon0 = punto_inicio
        mapa = folium.Map(location=[lat0, lon0], zoom_start=zoom_start)
        
        # Agregar punto de inicio
        folium.Marker(
            [lat0, lon0],
            popup=" Punto de Inicio",
            icon=folium.Icon(color='black', icon='play')
        ).add_to(mapa)
        
        # Dibujar rutas
        for algo, data in resultados.items():
            if not data['ruta']:
                continue
            
            ruta = data['ruta']
            color = self.colores_folium.get(algo, 'gray')
            
            # Extraer coordenadas
            coords = [[grafo.nodes[n]['y'], grafo.nodes[n]['x']] for n in ruta]
            
            # Agregar línea
            folium.PolyLine(
                coords,
                color=color,
                weight=4,
                opacity=0.7,
                popup=f"{algo}: {data['hospital']}"
            ).add_to(mapa)
            
            # Agregar hospital destino
            hospital_lat = grafo.nodes[ruta[-1]]['y']
            hospital_lon = grafo.nodes[ruta[-1]]['x']
            
            folium.Marker(
                [hospital_lat, hospital_lon],
                popup=f" {data['hospital']}",
                icon=folium.Icon(color=color, icon='plus')
            ).add_to(mapa)
        
        # Agregar leyenda
        legend_html = '''
        <div style="position:fixed; top:10px; right:10px; z-index:1000;
                    background:white; padding:10px; border:2px solid grey;
                    border-radius:5px; font-size:13px">
          <b>Leyenda</b><br>
          <span style="color:red">──</span> BFS<br>
          <span style="color:blue">──</span> Dijkstra<br>
          <span style="color:green">──</span> A*
        </div>
        '''
        mapa.get_root().html.add_child(folium.Element(legend_html))
        
        return mapa
    
    def guardar_mapa(self, mapa, filepath: str):
        """
        Guarda un mapa interactivo en HTML.
        
        Args:
            mapa: Objeto folium.Map
            filepath: Ruta del archivo de salida
        """
        if mapa is None:
            return
        
        mapa.save(filepath)
        print(f"  Mapa guardado en: {filepath}")
