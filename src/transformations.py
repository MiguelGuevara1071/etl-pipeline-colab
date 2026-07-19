# Transformaciones de negocio para el pipeline ETL.
# Soporta nombres de columnas en español e inglés.

from typing import Dict, List, Optional
import pandas as pd
import numpy as np

from src.column_mapping import normalizar_columnas


AGE_GROUPS = [0, 25, 40, 55, 100]
AGE_LABELS = ['junior', 'adult', 'senior', 'elder']
HOUR_BINS = [0, 20, 35, 45, 60, 100]
HOUR_LABELS = ['part_time', 'reduced_full', 'standard', 'extended', 'overworked']
HOURS_THRESHOLD = 60

EDUCATION_LEVEL_MAP = {
    'Preschool': 0, '1st-4th': 1, '5th-6th': 2, '7th-8th': 3, '9th': 4,
    '10th': 5, '11th': 6, '12th': 7, 'HS-grad': 8,
    'Some-college': 9, 'Assoc-voc': 10, 'Assoc-acdm': 11,
    'Bachelors': 12, 'Masters': 13, 'Prof-school': 14, 'Doctorate': 15
}

EDUCATION_ORDER = [
    'Preschool', '1st-4th', '5th-6th', '7th-8th', '9th', '10th', '11th', '12th',
    'HS-grad', 'Some-college', 'Assoc-voc', 'Assoc-acdm',
    'Bachelors', 'Masters', 'Prof-school', 'Doctorate'
]

PROFESSIONAL_KEYWORDS = ['Prof-specialty', 'Exec-managerial', 'Tech-support']

# Etiquetas en español para las nuevas columnas
AGE_LABELS_ES = ['joven', 'adulto', 'mayor', 'anciano']
HOUR_LABELS_ES = ['medio_tiempo', 'reducido_completo', 'estandar', 'extendido', 'sobrecargado']


def create_age_groups(df: pd.DataFrame, column: str = 'age') -> pd.DataFrame:
    df = df.copy()
    df['age_group'] = pd.cut(df[column], bins=AGE_GROUPS, labels=AGE_LABELS, include_lowest=True)
    return df


def create_work_hours_features(df: pd.DataFrame, column: str = 'hours_per_week') -> pd.DataFrame:
    df = df.copy()
    df['is_overworked'] = (df[column] > HOURS_THRESHOLD).astype(int)
    df['work_hours_category'] = pd.cut(df[column], bins=HOUR_BINS, labels=HOUR_LABELS, include_lowest=True)
    df['work_life_balance_score'] = (
        (1 - (df[column] - df[column].min()) / (df[column].max() - df[column].min() + 1e-10)) * 100
    ).round(1)
    return df


def create_capital_features(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df['total_capital'] = df['capital_gain'] - df['capital_loss']
    df['has_capital_gain'] = (df['capital_gain'] > 0).astype(int)
    df['has_capital_loss'] = (df['capital_loss'] > 0).astype(int)
    return df


def create_income_target(df: pd.DataFrame, column: str = 'income') -> pd.DataFrame:
    df = df.copy()
    df['income_binary'] = (df[column] == '>50K').astype(int)
    return df


def map_education_level(df: pd.DataFrame, column: str = 'education') -> pd.DataFrame:
    df = df.copy()
    df['education_level'] = df[column].map(EDUCATION_LEVEL_MAP)
    return df


def apply_business_rules(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    capital_threshold = df['total_capital'].quantile(0.9) if 'total_capital' in df.columns else 0
    df['high_value_individual'] = (
        (df['income_binary'] == 1) & (df['total_capital'] > capital_threshold)
    ).astype(int)
    if 'occupation' in df.columns:
        df['is_professional_role'] = df['occupation'].isin(PROFESSIONAL_KEYWORDS).astype(int)
    df['is_valid_record'] = 1
    return df


def run_all_transformations(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df = normalizar_columnas(df, a_idioma='ingles')
    df = create_age_groups(df)
    df = create_work_hours_features(df)
    df = create_capital_features(df)
    df = create_income_target(df)
    df = map_education_level(df)
    df = apply_business_rules(df)
    return df
