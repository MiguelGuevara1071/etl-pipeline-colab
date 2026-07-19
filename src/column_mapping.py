# Mapeo de columnas entre español e ingles para el pipeline ETL

MAPEO_COLUMNAS = {
    # Español -> Ingles (UCI Adult)
    'edad': 'age',
    'tipo_empleo': 'workclass',
    'peso_muestral': 'fnlwgt',
    'educacion': 'education',
    'nivel_educacion': 'education_num',
    'estado_civil': 'marital_status',
    'ocupacion': 'occupation',
    'relacion': 'relationship',
    'raza': 'race',
    'sexo': 'sex',
    'ganancia_capital': 'capital_gain',
    'perdida_capital': 'capital_loss',
    'horas_semana': 'hours_per_week',
    'pais_origen': 'native_country',
    'ingreso': 'income',
}

COLUMNAS_ESPANOL = list(MAPEO_COLUMNAS.keys())
COLUMNAS_INGLES = list(MAPEO_COLUMNAS.values())


def normalizar_columnas(df, a_idioma='ingles'):
    """
    Normaliza los nombres de columnas a ingles o espanol.

    Parametros:
        df: DataFrame con columnas en espanol o ingles
        a_idioma: 'ingles' o 'espanol'

    Retorna:
        DataFrame con columnas renombradas
    """
    if a_idioma == 'ingles':
        mapeo = {k: v for k, v in MAPEO_COLUMNAS.items() if k in df.columns}
    else:
        mapeo = {v: k for k, v in MAPEO_COLUMNAS.items() if v in df.columns}

    if mapeo:
        return df.rename(columns=mapeo)
    return df


def detectar_idioma_columnas(df):
    """
    Detecta si las columnas estan en espanol o ingles.

    Retorna:
        'espanol', 'ingles' o None si no se puede detectar
    """
    cols = set(df.columns)
    if cols & set(COLUMNAS_ESPANOL):
        return 'espanol'
    if cols & set(COLUMNAS_INGLES):
        return 'ingles'
    return None
