"""
Módulo para carga y limpieza de datos de establecimientos de salud.
"""

import pandas as pd
from pathlib import Path
from typing import List, Dict
import os


class DataLoader:
    """Carga y limpia datos de establecimientos de salud de Lima."""
    
    # Categorías válidas para hospitales de emergencia
    CATEGORIAS_VALIDAS = ['II-1', 'II-2', 'III-1', 'III-2', 'III-E']
    
    # Rango de coordenadas válidas para Lima
    LAT_MIN, LAT_MAX = -13, -11
    LON_MIN, LON_MAX = -78, -76
    
    def __init__(self, data_dir: str = None):
        """
        Inicializa el cargador de datos.
        
        Args:
            data_dir: Directorio con los archivos CSV de distritos
        """
        if data_dir is None:
            # Por defecto usa data/raw/distritos
            base_path = Path(__file__).parent.parent
            data_dir = base_path / "data" / "raw" / "distritos"
        
        self.data_dir = Path(data_dir)
        
    def limpiar_dataset(self, df: pd.DataFrame, nombre: str) -> pd.DataFrame:
        """
        Limpia y filtra un dataset de establecimientos de salud.
        
        Args:
            df: DataFrame con datos crudos
            nombre: Nombre del distrito (para logging)
            
        Returns:
            DataFrame limpio y filtrado
        """
        # Normalizar nombres de columnas y texto
        df.columns = df.columns.str.strip()
        for col in ['Nombre del establecimiento', 'Categoria', 'Distrito', 'Estado']:
            if col in df.columns:
                df[col] = df[col].astype(str).str.strip().str.upper()
        
        # Filtrar categorías válidas y establecimientos activos
        df = df[df['Categoria'].isin(self.CATEGORIAS_VALIDAS)]
        df = df[df['Estado'] == 'ACTIVO']
        
        # Limpiar y validar coordenadas
        df['NORTE'] = pd.to_numeric(df['NORTE'], errors='coerce')
        df['ESTE'] = pd.to_numeric(df['ESTE'], errors='coerce')
        df = df.dropna(subset=['NORTE', 'ESTE'])
        df = df[
            (df['NORTE'].between(self.LAT_MIN, self.LAT_MAX)) & 
            (df['ESTE'].between(self.LON_MIN, self.LON_MAX))
        ]
        
        # Eliminar duplicados y renombrar coordenadas
        df = df.drop_duplicates(subset=['Nombre del establecimiento'])
        df['lat'] = df['NORTE']
        df['lon'] = df['ESTE']
        
        print(f"{nombre}: {len(df)} registros válidos")
        return df
    
    def cargar_distrito(self, nombre_archivo: str, nombre_distrito: str) -> pd.DataFrame:
        """
        Carga y limpia datos de un distrito específico.
        
        Args:
            nombre_archivo: Nombre del archivo CSV
            nombre_distrito: Nombre del distrito para logging
            
        Returns:
            DataFrame con datos del distrito
        """
        filepath = self.data_dir / nombre_archivo
        df = pd.read_csv(filepath, encoding='utf-8', sep=';')
        return self.limpiar_dataset(df, nombre_distrito)
    
    def cargar_todos_distritos(self) -> pd.DataFrame:
        """
        Carga datos de todos los distritos disponibles.
        
        Returns:
            DataFrame consolidado con todos los hospitales
        """
        distritos_config = [
            ('MIRAFLORES.csv', 'Miraflores'),
            ('SAN ISIDRO.csv', 'San Isidro'),
            ('SURCO.csv', 'Santiago de Surco'),
            ('JESUS MARIA.csv', 'Jesús María'),
            ('LA MOLINA.csv', 'La Molina'),
            ('BARRANCO.csv', 'Barranco'),
            ('SAN BORJA.csv', 'San Borja'),
            ('SAN MIGUEL.csv', 'San Miguel'),
            ('LINCE.csv', 'Lince'),
            ('PUEBLO LIBRE.csv', 'Pueblo Libre'),
            ('CHORRILLOS.csv', 'Chorrillos'),
            ('MAGDALENA DEL MAR.csv', 'Magdalena del Mar'),
            ('SAN JUAN DE MIRAFLORES.csv', 'San Juan de Miraflores'),
            ('SURQUILLO.csv', 'Surquillo'),
            ('CERCADO DE LIMA.csv', 'Cercado de Lima'),
            ('BREÑA.csv', 'Breña'),
        ]
        
        dataframes = []
        for archivo, nombre in distritos_config:
            try:
                df = self.cargar_distrito(archivo, nombre)
                dataframes.append(df)
            except FileNotFoundError:
                print(f"  Archivo no encontrado: {archivo}")
            except Exception as e:
                print(f" Error al cargar {archivo}: {e}")
        
        if not dataframes:
            raise ValueError("No se pudo cargar ningún archivo de distrito")
        
        # Concatenar todos los dataframes
        df_total = pd.concat(dataframes, ignore_index=True)
        
        # Seleccionar columnas relevantes
        columnas = ['Nombre del establecimiento', 'Categoria', 'Distrito', 'lat', 'lon']
        df_total = df_total[columnas]
        
        print(f"\n Total hospitales válidos: {len(df_total)}")
        return df_total
    
    def guardar_procesado(self, df: pd.DataFrame, output_path: str = None):
        """
        Guarda el dataset procesado.
        
        Args:
            df: DataFrame a guardar
            output_path: Ruta de salida (opcional)
        """
        if output_path is None:
            base_path = Path(__file__).parent.parent
            output_path = base_path / "data" / "processed" / "hospitales_lima.csv"
        
        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        
        df.to_csv(output_path, index=False, encoding='utf-8')
        print(f" Datos guardados en: {output_path}")


def obtener_hospitales_dict(df: pd.DataFrame) -> Dict[str, Dict[str, float]]:
    """
    Convierte el DataFrame de hospitales a diccionario.
    
    Args:
        df: DataFrame con hospitales
        
    Returns:
        Diccionario {nombre: {lat, lon, categoria}}
    """
    hospitales = {}
    for _, row in df.iterrows():
        hospitales[row['Nombre del establecimiento']] = {
            'lat': row['lat'],
            'lon': row['lon'],
            'categoria': row['Categoria'],
            'distrito': row['Distrito']
        }
    return hospitales
