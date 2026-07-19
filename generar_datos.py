#!/usr/bin/env python
# Script para generar dataset sintético de prueba
# Ejecutar: python generar_datos.py

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from src.generador_dataset import generar_datos_sinteticos, guardar_dataset


def main():
    print("=" * 60)
    print("  GENERADOR DE DATOS SINTÉTICOS - ETL Pipeline")
    print("=" * 60)

    # Configuracion
    CANTIDAD_FILAS = 50000
    RUTA_SALIDA = "data/raw/datos_sinteticos.csv"

    print(f"\nGenerando {CANTIDAD_FILAS:,} registros sintéticos...\n")

    df = generar_datos_sinteticos(
        filas=CANTIDAD_FILAS,
        semilla=42,
        porcentaje_nulos=0.03,
        porcentaje_outliers=0.005
    )

    guardar_dataset(df, RUTA_SALIDA)

    print("\n" + "=" * 60)
    print("  Resumen del dataset generado:")
    print(f"  - Registros: {len(df):,}")
    print(f"  - Columnas: {len(df.columns)}")
    print(f"  - Memoria: {df.memory_usage(deep=True).sum() / 1024**2:.2f} MB")
    print(f"  - Valores nulos: {df.isna().sum().sum():,}")
    print(f"  - Duplicados: {df.duplicated().sum():,}")
    print(f"  - Archivo: {RUTA_SALIDA}")
    print("=" * 60)

    print("\n OK. Ahora puedes usar el notebook 'notebooks/etl_pipeline.ipynb'")
    print("   con los datos generados localmente. Abrelo en Google Colab o Jupyter.")


if __name__ == "__main__":
    main()
