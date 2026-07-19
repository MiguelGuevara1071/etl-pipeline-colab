# Suite de tests para el pipeline ETL.
# Ejecutar: pytest tests/ -v --cov=src

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

import pytest
import pandas as pd
import numpy as np
from src.data_quality import (
    detectar_valores_nulos,
    detectar_outliers_iqr,
    detectar_duplicados,
    calcular_puntaje_calidad,
    imputar_valores_nulos,
    estandarizar_nombres_columnas,
    capar_outliers,
)
from src.transformations import (
    create_age_groups,
    create_work_hours_features,
    create_capital_features,
    create_income_target,
    map_education_level,
    apply_business_rules,
    run_all_transformations,
)
from src.column_mapping import normalizar_columnas, detectar_idioma_columnas


@pytest.fixture
def df_ejemplo() -> pd.DataFrame:
    return pd.DataFrame({
        'age': [25, 30, 45, 60, 80, 35],
        'workclass': ['Private', 'Self-emp', None, 'Private', 'Gov', 'Private'],
        'education': ['Bachelors', 'HS-grad', 'Masters', 'Doctorate', 'Some-college', 'Bachelors'],
        'education_num': [13, 9, 14, 16, 10, 13],
        'occupation': ['Prof-specialty', 'Sales', None, 'Exec-managerial', 'Other-service', 'Prof-specialty'],
        'hours_per_week': [40, 45, 50, 65, 30, 120],
        'capital_gain': [0, 1000, 5000, 0, 0, 20000],
        'capital_loss': [0, 0, 0, 500, 100, 0],
        'income': ['>50K', '<=50K', '>50K', '>50K', '<=50K', '>50K'],
        'sex': ['Male', 'Female', 'Male', 'Male', 'Female', 'Male'],
        'race': ['White', 'Black', 'White', 'White', 'Asian', 'White'],
        'native_country': ['United-States', None, 'United-States', 'Germany', 'Mexico', 'United-States'],
    })


class TestCalidadDatos:
    def test_detectar_valores_nulos(self, df_ejemplo):
        resultado = detectar_valores_nulos(df_ejemplo)
        assert 'nulos' in resultado.columns
        assert resultado['nulos'].sum() > 0

    def test_detectar_outliers_iqr(self, df_ejemplo):
        outliers = detectar_outliers_iqr(df_ejemplo, 'hours_per_week')
        assert outliers.sum() > 0

    def test_detectar_duplicados(self, df_ejemplo):
        resultado = detectar_duplicados(df_ejemplo)
        assert 'duplicados_exactos' in resultado

    def test_calcular_puntaje_calidad(self, df_ejemplo):
        puntaje = calcular_puntaje_calidad(df_ejemplo)
        assert 'puntaje_calidad_general' in puntaje
        assert 0 <= puntaje['puntaje_calidad_general'] <= 100

    def test_imputar_valores_nulos(self, df_ejemplo):
        resultado = imputar_valores_nulos(df_ejemplo)
        assert resultado.isna().sum().sum() == 0

    def test_estandarizar_nombres(self, df_ejemplo):
        df_rename = estandarizar_nombres_columnas(df_ejemplo)
        for col in df_rename.columns:
            assert col == col.lower()

    def test_capar_outliers(self, df_ejemplo):
        resultado = capar_outliers(df_ejemplo, ['hours_per_week'])
        max_original = df_ejemplo['hours_per_week'].quantile(0.99)
        assert resultado['hours_per_week'].max() <= max_original


class TestTransformaciones:
    def test_crear_grupos_edad(self, df_ejemplo):
        resultado = create_age_groups(df_ejemplo)
        assert 'age_group' in resultado.columns
        assert resultado['age_group'].nunique() == 4

    def test_crear_caracteristicas_horas(self, df_ejemplo):
        resultado = create_work_hours_features(df_ejemplo)
        assert 'is_overworked' in resultado.columns
        assert 'work_hours_category' in resultado.columns
        assert 'work_life_balance_score' in resultado.columns

    def test_crear_caracteristicas_capital(self, df_ejemplo):
        resultado = create_capital_features(df_ejemplo)
        assert 'total_capital' in resultado.columns
        assert 'has_capital_gain' in resultado.columns
        assert resultado['has_capital_gain'].sum() > 0

    def test_crear_objetivo_ingreso(self, df_ejemplo):
        resultado = create_income_target(df_ejemplo)
        assert 'income_binary' in resultado.columns
        assert resultado['income_binary'].dtype == int

    def test_mapear_nivel_educacion(self, df_ejemplo):
        resultado = map_education_level(df_ejemplo)
        assert 'education_level' in resultado.columns
        assert resultado['education_level'].notna().all()

    def test_aplicar_reglas_negocio(self, df_ejemplo):
        df = create_capital_features(df_ejemplo)
        df = create_income_target(df)
        resultado = apply_business_rules(df)
        assert 'high_value_individual' in resultado.columns
        assert 'is_valid_record' in resultado.columns

    def test_ejecutar_todas_transformaciones(self, df_ejemplo):
        resultado = run_all_transformations(df_ejemplo)
        assert len(resultado.columns) > len(df_ejemplo.columns)


class TestPipelineCompleto:
    def test_pipeline_completo(self):
        df = pd.DataFrame({
            'age': [28, 52],
            'workclass': ['Private', None],
            'fnlwgt': [200000, 150000],
            'education': ['Bachelors', 'HS-grad'],
            'education_num': [13, 9],
            'marital_status': ['Never-married', 'Married-civ-spouse'],
            'occupation': ['Prof-specialty', 'Sales'],
            'relationship': ['Not-in-family', 'Husband'],
            'race': ['White', 'White'],
            'sex': ['Male', 'Female'],
            'capital_gain': [0, 5000],
            'capital_loss': [0, 0],
            'hours_per_week': [40, 50],
            'native_country': ['United-States', 'United-States'],
            'income': ['<=50K', '>50K'],
        })
        df_limpio = imputar_valores_nulos(df)
        df_limpio = estandarizar_nombres_columnas(df_limpio)
        puntaje = calcular_puntaje_calidad(df_limpio)
        assert puntaje['puntaje_calidad_general'] >= 90
        df_transformado = run_all_transformations(df_limpio)
        assert len(df_transformado.columns) >= 20

    def test_pipeline_con_espanol(self):
        df_es = pd.DataFrame({
            'edad': [28, 52],
            'tipo_empleo': ['Privado', None],
            'peso_muestral': [200000, 150000],
            'educacion': ['Licenciatura', 'Prepa-terminada'],
            'nivel_educacion': [13, 9],
            'estado_civil': ['Nunca-casado', 'Casado-conyuge-presente'],
            'ocupacion': ['Profesional-especializado', 'Ventas'],
            'relacion': ['No-familiar', 'Esposo'],
            'raza': ['Blanco', 'Blanco'],
            'sexo': ['Masculino', 'Femenino'],
            'ganancia_capital': [0, 5000],
            'perdida_capital': [0, 0],
            'horas_semana': [40, 50],
            'pais_origen': ['Estados-Unidos', 'Estados-Unidos'],
            'ingreso': ['<=50K', '>50K'],
        })
        df_norm = normalizar_columnas(df_es, a_idioma='ingles')
        df_limpio = imputar_valores_nulos(df_norm)
        df_limpio = estandarizar_nombres_columnas(df_limpio)
        puntaje = calcular_puntaje_calidad(df_limpio)
        assert puntaje['puntaje_calidad_general'] >= 90
        df_transformado = run_all_transformations(df_limpio)
        assert len(df_transformado.columns) >= 20

    def test_detectar_idioma(self):
        df_es = pd.DataFrame({'edad': [1], 'tipo_empleo': ['A']})
        assert detectar_idioma_columnas(df_es) == 'espanol'
        df_en = pd.DataFrame({'age': [1], 'workclass': ['A']})
        assert detectar_idioma_columnas(df_en) == 'ingles'
