# Sistema de Búsqueda de Rutas de Emergencia para Ambulancias

**Lima Metropolitana - Comparativa de Algoritmos BFS · Dijkstra · A***

Sistema inteligente para encontrar las rutas óptimas de ambulancias hacia hospitales de emergencia en Lima Metropolitana, comparando tres algoritmos clásicos de teoría de grafos.

##  Descripción

Este proyecto implementa y compara tres algoritmos de búsqueda de rutas:

- **BFS (Breadth-First Search)**: Explora nivel por nivel, minimizando el número de intersecciones
- **Dijkstra**: Algoritmo informado por costos que encuentra la ruta de menor distancia
- **A***: Búsqueda heurística que combina costo real + estimación al objetivo

Los algoritmos operan sobre grafos de red vial reales obtenidos de OpenStreetMap, considerando 51 hospitales de categoría II y III en 16 distritos de Lima.

##  Estructura del Proyecto

```
emergency-routes-lima/
│
├── data/
│   ├── raw/
│   │   └── distritos/          # CSVs con datos de hospitales
│   └── processed/              # Datos procesados
│
├── src/                        # Código fuente
│   ├── __init__.py
│   ├── data_loader.py         # Carga y limpieza de datos
│   ├── graph_builder.py       # Construcción de grafos
│   ├── algorithms.py          # Implementación BFS, Dijkstra, A*
│   ├── visualization.py       # Visualización de resultados
│   └── utils.py               # Funciones auxiliares
│
├── config/
│   ├── __init__.py
│   └── settings.py            # Configuración centralizada
│
├── notebooks/                  # Análisis exploratorio
│   └── sistema_completo.ipynb # Notebook original
│
├── results/                   # Resultados generados
│   ├── figures/
│   └── metrics/
│
├── docs/
│   └── Articulo_grupo_01.pdf  # Documentación del proyecto
│
├── main.py                    # Script principal
├── requirements.txt           # Dependencias
└── README.md                  # Este archivo
```

##  Instalación

### Requisitos Previos

- Python 3.8 o superior
- pip (gestor de paquetes de Python)

### Instalación de Dependencias

```bash
# Clonar o descargar el repositorio
cd emergency-routes-lima

# Instalar dependencias
pip install -r requirements.txt
```

### Dependencias Principales

- `osmnx`: Descarga y análisis de redes viales de OpenStreetMap
- `networkx`: Manipulación de grafos
- `pandas`: Procesamiento de datos
- `matplotlib`: Visualización estática
- `folium`: Mapas interactivos
- `geopandas`: Análisis geoespacial

##  Uso

### Ejecución Básica

```bash
python main.py
```

Este comando ejecutará:
1. Carga de datos de hospitales de Lima
2. Construcción del grafo de red vial
3. Comparación de los 3 algoritmos
4. Generación de visualizaciones y métricas

### Uso Programático

```python
from src.data_loader import DataLoader
from src.graph_builder import GraphBuilder
from src.algorithms import busqueda_dijkstra

# Cargar hospitales
loader = DataLoader()
df_hospitales = loader.cargar_todos_distritos()

# Construir grafo
builder = GraphBuilder()
grafo = builder.construir_grafo_punto(-12.120, -77.030, dist=5000)

# Buscar ruta
nodo_inicio = builder.obtener_nodo_mas_cercano(grafo, -12.120, -77.030)
nodo_destino = builder.obtener_nodo_mas_cercano(grafo, -12.090, -77.035)
ruta, expandidos, tiempo = busqueda_dijkstra(grafo, nodo_inicio, nodo_destino)
```

### Notebooks Jupyter

Para análisis interactivo, usa los notebooks en la carpeta `notebooks/`:

```bash
jupyter notebook notebooks/sistema_completo.ipynb
```

##  Datos

### Fuente de Datos

- **Hospitales**: SUSALUD-RENIPRESS (Registro Nacional de Instituciones Prestadoras de Servicios de Salud)
- **Red Vial**: OpenStreetMap a través de la API de OSMnx

### Criterios de Filtrado

Los hospitales incluidos cumplen:
-  Categoría: II-1, II-2, III-1, III-2, III-E (capacidad de emergencia)
-  Estado: ACTIVO
-  Ubicación: 16 distritos de Lima Metropolitana
-  Coordenadas válidas dentro del rango de Lima

**Total**: 51 hospitales de emergencia

### Distritos Incluidos

Miraflores, San Isidro, Santiago de Surco, Jesús María, La Molina, Barranco, San Borja, San Miguel, Lince, Pueblo Libre, Chorrillos, Magdalena del Mar, San Juan de Miraflores, Surquillo, Cercado de Lima, Breña

##  Pruebas

Ejecutar las pruebas unitarias de los algoritmos:

```bash
python -m src.algorithms
```

##  Métricas Evaluadas

Para cada ruta encontrada, el sistema calcula:

- **Intersecciones**: Número de nodos en la ruta
- **Distancia**: Distancia total en kilómetros
- **Nodos expandidos**: Eficiencia del algoritmo
- **Tiempo de ejecución**: Performance computacional
- **Tiempo estimado**: Estimación de llegada (40 km/h promedio)

##  Resultados Esperados

### Comparativa de Algoritmos

| Algoritmo | Ventaja | Desventaja |
|-----------|---------|------------|
| **BFS** | Menos intersecciones | Mayor distancia |
| **Dijkstra** | Menor distancia | Más nodos explorados |
| **A*** | Balance óptimo | Requiere heurística |

### Ejemplo de Salida

```
  [BFS]
    Hospital         : HOSPITAL MARIA AUXILIADORA
    Intersecciones   : 63
    Distancia        : 8.45 km
    Nodos expandidos : 2847
    Tiempo estimado  : 12.68 min
    Tiempo CPU       : 0.00421 s

  [Dijkstra]
    Hospital         : CLINICA SANTA MARTHA DEL SUR
    Intersecciones   : 74
    Distancia        : 7.23 km
    Nodos expandidos : 3156
    Tiempo estimado  : 10.85 min
    Tiempo CPU       : 0.00512 s
```

##  Visualizaciones

El sistema genera:

1. **Mapas interactivos (HTML)**: Rutas superpuestas con colores distintivos
2. **Gráficos estáticos (PNG)**: Comparaciones visuales
3. **Tablas comparativas**: Métricas lado a lado

Los resultados se guardan en `results/`.

##  Configuración

Edita `config/settings.py` para personalizar:

- Bounding box de Lima
- Velocidad promedio de ambulancias
- Escenarios de prueba
- Colores de visualización
- Tipos de red vial ('drive', 'walk', 'bike')

##  Contribuciones

Desarrollado por **Grupo 01** como proyecto de Teoría de Grafos.

##  Licencia

Este proyecto es de uso académico.

##  Referencias

- [OSMnx Documentation](https://osmnx.readthedocs.io/)
- [NetworkX Documentation](https://networkx.org/)
- Datos SUSALUD-RENIPRESS: Portal de Datos Abiertos del MINSA

##  Solución de Problemas

### Error: No se puede descargar el grafo

Verifica tu conexión a internet. OSMnx descarga datos de OpenStreetMap.

### Error: Archivo CSV no encontrado

Asegúrate de que los archivos CSV estén en `data/raw/distritos/`.

### Error: folium no disponible

Instala folium: `pip install folium`

##  Contacto

Para preguntas o sugerencias sobre el proyecto, consulta la documentación en `docs/Articulo_grupo_01.pdf`.

---

**Última actualización**: 2026
