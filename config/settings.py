"""
Configuración centralizada del proyecto.
"""

from pathlib import Path

# Rutas del proyecto
BASE_DIR = Path(__file__).parent.parent
DATA_DIR = BASE_DIR / "data"
RAW_DATA_DIR = DATA_DIR / "raw" / "distritos"
PROCESSED_DATA_DIR = DATA_DIR / "processed"
RESULTS_DIR = BASE_DIR / "results"
FIGURES_DIR = RESULTS_DIR / "figures"
METRICS_DIR = RESULTS_DIR / "metrics"

# Crear directorios si no existen
for dir_path in [PROCESSED_DATA_DIR, FIGURES_DIR, METRICS_DIR]:
    dir_path.mkdir(parents=True, exist_ok=True)

# Configuración de datos
CATEGORIAS_HOSPITALES = ['II-1', 'II-2', 'III-1', 'III-2', 'III-E']
DISTRITOS_LIMA = [
    'Miraflores', 'San Isidro', 'Santiago de Surco', 'Jesús María',
    'La Molina', 'Barranco', 'San Borja', 'San Miguel', 'Lince',
    'Pueblo Libre', 'Chorrillos', 'Magdalena del Mar',
    'San Juan de Miraflores', 'Surquillo', 'Cercado de Lima', 'Breña'
]

# Configuración de red vial
NETWORK_TYPE = 'drive'  # 'drive', 'walk', 'bike', 'all'
VELOCIDAD_PROMEDIO_KMH = 40  # Velocidad promedio de ambulancia en Lima

# Coordenadas de Lima Metropolitana (bounding box)
LIMA_BBOX = {
    'north': -12.00,
    'south': -12.20,
    'east': -76.90,
    'west': -77.10
}

# Configuración de visualización
FIGSIZE_DEFAULT = (12, 12)
ZOOM_MAPA = 14
COLORES_ALGORITMOS = {
    'BFS': 'red',
    'Dijkstra': 'blue',
    'A*': 'green'
}

# Escenarios de prueba predefinidos
ESCENARIOS = {
    'escenario_1': {
        'nombre': 'Emergencia en Miraflores',
        'lat': -12.120,
        'lon': -77.030,
        'descripcion': 'Accidente en Av. Larco con Benavides'
    },
    'escenario_2': {
        'nombre': 'Emergencia en San Isidro',
        'lat': -12.090,
        'lon': -77.035,
        'descripcion': 'Incidente en zona financiera'
    },
    'escenario_3': {
        'nombre': 'Emergencia en Surco',
        'lat': -12.130,
        'lon': -76.990,
        'descripcion': 'Accidente en zona residencial'
    }
}
