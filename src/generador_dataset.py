# Generador de datos sintéticos para el pipeline ETL
# Simula un dataset de ingresos con problemas de calidad realistas

import numpy as np
import pandas as pd
from pathlib import Path
from typing import Optional


COLUMNAS = [
    'edad', 'tipo_empleo', 'peso_muestral', 'educacion', 'nivel_educacion',
    'estado_civil', 'ocupacion', 'relacion', 'raza', 'sexo',
    'ganancia_capital', 'perdida_capital', 'horas_semana', 'pais_origen', 'ingreso'
]

TIPOS_EMPLEO = [
    'Privado', 'Cuenta-propia-no-inc', 'Cuenta-propia-inc', 'Gobierno-Federal',
    'Gobierno-Local', 'Gobierno-Estatal', 'Sin-pago', 'Nunca-trabajo'
]

EDUCACIONES = [
    'Licenciatura', 'Prepa-terminada', 'Maestria', 'Asociado-academico', 'Asociado-vocacional',
    'Doctorado', 'Escuela-profesional', 'Universidad-incompleta', '11o-grado', '10o-grado',
    '7o-8o-grado', '9o-grado', '12o-grado', '1o-4o-grado', '5o-6o-grado', 'Preescolar'
]

ESTADOS_CIVILES = [
    'Casado-conyuge-presente', 'Divorciado', 'Nunca-casado',
    'Separado', 'Viudo', 'Casado-conyuge-ausente', 'Casado-FA'
]

OCUPACIONES = [
    'Soporte-tecnico', 'Oficio-reparacion', 'Otros-servicios', 'Ventas',
    'Ejecutivo-gerencial', 'Profesional-especializado', 'Mantenimiento-limpieza',
    'Operador-maquinaria', 'Administrativo-oficina', 'Agricultura-pesca',
    'Transporte-mudanza', 'Servicio-domestico', 'Servicio-proteccion', 'Fuerzas-armadas'
]

RELACIONES = ['Esposa', 'Hijo-propio', 'Esposo', 'No-familiar', 'Otro-familiar', 'Soltero']
RAZAS = ['Blanco', 'Negro', 'Asiatico-Isleno', 'Indio-Americano-Esquimal', 'Otro']
SEXOS = ['Masculino', 'Femenino']

PAISES = [
    'Estados-Unidos', 'Mexico', 'Filipinas', 'Alemania', 'Canada',
    'Puerto-Rico', 'El-Salvador', 'India', 'Cuba', 'Inglaterra', 'Otro'
]


def generar_datos_sinteticos(
    filas: int = 50000,
    semilla: int = 42,
    porcentaje_nulos: float = 0.03,
    porcentaje_outliers: float = 0.005
) -> pd.DataFrame:
    """
    Genera un dataset sintético realista con problemas de calidad intencionales.

    Parametros:
        filas: Cantidad de registros a generar
        semilla: Semilla para reproducibilidad
        porcentaje_nulos: Proporcion de valores nulos a introducir
        porcentaje_outliers: Proporcion de outliers a introducir

    Retorna:
        DataFrame con datos sintéticos
    """
    rng = np.random.default_rng(semilla)

    edades = rng.integers(17, 90, filas)

    df = pd.DataFrame({
        'edad': edades,
        'tipo_empleo': rng.choice(TIPOS_EMPLEO, filas, p=[0.55, 0.12, 0.08, 0.05, 0.07, 0.06, 0.04, 0.03]),
        'peso_muestral': rng.integers(10000, 1500000, filas),
        'educacion': rng.choice(EDUCACIONES, filas),
        'nivel_educacion': rng.integers(1, 16, filas),
        'estado_civil': rng.choice(ESTADOS_CIVILES, filas),
        'ocupacion': rng.choice(OCUPACIONES, filas),
        'relacion': rng.choice(RELACIONES, filas),
        'raza': rng.choice(RAZAS, filas, p=[0.75, 0.12, 0.06, 0.04, 0.03]),
        'sexo': rng.choice(SEXOS, filas, p=[0.55, 0.45]),
        'ganancia_capital': rng.exponential(scale=500, size=filas).astype(int),
        'perdida_capital': rng.exponential(scale=100, size=filas).astype(int),
        'horas_semana': rng.normal(40, 10, filas).clip(1, 99).astype(int),
        'pais_origen': rng.choice(PAISES, filas, p=[0.70, 0.08, 0.05, 0.04, 0.03, 0.03, 0.02, 0.02, 0.01, 0.01, 0.01]),
        'ingreso': rng.choice(['<=50K', '>50K'], filas, p=[0.76, 0.24]),
    })

    # Introducir valores nulos realistas (~3% en columnas seleccionadas)
    for columna in ['tipo_empleo', 'ocupacion', 'pais_origen']:
        indices_nulos = rng.choice(df.index, size=int(filas * porcentaje_nulos), replace=False)
        df.loc[indices_nulos, columna] = None

    # Introducir outliers en horas_semana
    indices_outliers = rng.choice(df.index, size=int(filas * porcentaje_outliers), replace=False)
    df.loc[indices_outliers, 'horas_semana'] = rng.integers(100, 150, len(indices_outliers))

    # Introducir algunos registros duplicados
    duplicar = int(filas * 0.002)
    if duplicar > 0:
        indices_dup = rng.choice(df.index, size=duplicar, replace=False)
        df_dup = df.iloc[:duplicar].copy()
        if len(df_dup) > 0:
            df = pd.concat([df, df_dup], ignore_index=True)

    print(f"Dataset generado: {len(df):,} filas x {len(df.columns)} columnas")
    print(f"  - Valores nulos: {df.isna().sum().sum():,}")
    print(f"  - Duplicados: {df.duplicated().sum():,}")
    print(f"  - Outliers en horas_semana >100: {(df['horas_semana'] > 100).sum():,}")

    return df


def guardar_dataset(
    df: pd.DataFrame,
    ruta: str = "data/raw/datos_sinteticos.csv",
    incluir_encabezado: bool = True
) -> Path:
    """
    Guarda el dataset generado en formato CSV.

    Parametros:
        df: DataFrame a guardar
        ruta: Ruta del archivo de salida
        incluir_encabezado: Si incluye nombres de columna

    Retorna:
        Path del archivo guardado
    """
    ruta_path = Path(ruta)
    ruta_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(ruta_path, index=False, encoding='utf-8')
    print(f"Dataset guardado en: {ruta_path.resolve()}")
    print(f"Tamaño: {ruta_path.stat().st_size / 1024:.1f} KB")
    return ruta_path


if __name__ == "__main__":
    df = generar_datos_sinteticos(filas=50000)
    guardar_dataset(df, "data/raw/datos_sinteticos.csv")
    print("\n Vista previa:")
    print(df.head(3).to_string(index=False))
