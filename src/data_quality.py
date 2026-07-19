# Utilidades de calidad de datos para el pipeline ETL.

from typing import Dict, List, Optional, Tuple
import pandas as pd
import numpy as np


def detectar_valores_nulos(df: pd.DataFrame) -> pd.DataFrame:
    missing = df.isna()
    total = len(df)
    analisis = pd.DataFrame({
        'columna': df.columns,
        'tipo_dato': df.dtypes.values,
        'no_nulos': df.count().values,
        'nulos': missing.sum().values,
        'porcentaje_nulos': (missing.sum().values / total * 100).round(2),
        'cardinalidad': df.nunique().values,
    })
    return analisis.sort_values('porcentaje_nulos', ascending=False)


def detectar_outliers_iqr(df: pd.DataFrame, columna: str) -> pd.Series:
    Q1 = df[columna].quantile(0.25)
    Q3 = df[columna].quantile(0.75)
    IQR = Q3 - Q1
    inferior = Q1 - 1.5 * IQR
    superior = Q3 + 1.5 * IQR
    return (df[columna] < inferior) | (df[columna] > superior)


def detectar_duplicados(df: pd.DataFrame, subset: Optional[List[str]] = None) -> Dict:
    exactos = df.duplicated(keep=False).sum()
    resultado = {'duplicados_exactos': exactos, 'porcentaje_duplicados': round(exactos / len(df) * 100, 3)}
    if subset:
        duplicados_clave = df.duplicated(subset=subset, keep=False).sum()
        resultado['duplicados_por_clave'] = duplicados_clave
    return resultado


def calcular_puntaje_calidad(df: pd.DataFrame) -> Dict:
    total_celdas = df.shape[0] * df.shape[1]
    completitud = 1 - (df.isna().sum().sum() / total_celdas)
    unicidad = 1 - (df.duplicated().sum() / df.shape[0])
    df_numerico = df.select_dtypes(include=[np.number])
    if df_numerico.shape[1] > 0:
        validez_numerica = df_numerico.notna().sum().sum() / (df_numerico.shape[0] * df_numerico.shape[1])
    else:
        validez_numerica = 1.0
    puntaje = (completitud * 0.4 + unicidad * 0.3 + validez_numerica * 0.3) * 100
    return {
        'puntaje_completitud': round(completitud * 100, 2),
        'puntaje_unicidad': round(unicidad * 100, 2),
        'puntaje_validez': round(validez_numerica * 100, 2),
        'puntaje_calidad_general': round(puntaje, 2),
    }


def imputar_valores_nulos(df: pd.DataFrame, estrategia: str = 'auto') -> pd.DataFrame:
    df = df.copy()
    for col in df.columns:
        if df[col].isna().sum() == 0:
            continue
        es_texto = pd.api.types.is_string_dtype(df[col]) or df[col].dtype == 'object'
        if es_texto or estrategia == 'moda':
            moda = df[col].mode().iloc[0] if not df[col].mode().empty else 'Desconocido'
            df[col] = df[col].fillna(moda)
        else:
            mediana = df[col].median()
            df[col] = df[col].fillna(mediana)
    return df


def estandarizar_nombres_columnas(df: pd.DataFrame) -> pd.DataFrame:
    mapeo = {}
    for col in df.columns:
        nuevo = col.strip().lower().replace('-', '_').replace(' ', '_')
        mapeo[col] = nuevo
    return df.rename(columns=mapeo)


def capar_outliers(df: pd.DataFrame, columnas: List[str], inferior_q: float = 0.01, superior_q: float = 0.99) -> pd.DataFrame:
    df = df.copy()
    for col in columnas:
        if col in df.columns:
            inferior = df[col].quantile(inferior_q)
            superior = df[col].quantile(superior_q)
            df[col] = df[col].clip(inferior, superior)
    return df
