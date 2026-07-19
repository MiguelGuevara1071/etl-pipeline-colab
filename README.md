
<p align="center">
  <img src="https://img.shields.io/badge/Python-3.8%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Pandas-2.0%2B-150458?style=for-the-badge&logo=pandas&logoColor=white" alt="Pandas">
  <img src="https://img.shields.io/badge/Parquet-Snappy-2C8E5C?style=for-the-badge" alt="Parquet">
  <img src="https://img.shields.io/badge/Google_Colab-Open-F9AB00?style=for-the-badge&logo=googlecolab&logoColor=white" alt="Colab">
  <img src="https://img.shields.io/badge/Licencia-MIT-22BB33?style=for-the-badge" alt="License">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Tests-17%20passed-22BB33?style=flat-square" alt="Tests">
  <img src="https://img.shields.io/badge/Cobertura-98%25-22BB33?style=flat-square" alt="Coverage">
  <img src="https://img.shields.io/badge/Datos-50.100%20registros-3776AB?style=flat-square" alt="Data">
</p>

<br>

<p align="center">
  <h1 align="center">📊 Pipeline ETL con Python y Pandas</h1>
  <p align="center">
    <em>Proyecto profesional de portafolio — Data Engineering</em>
    <br>
    Pipeline ETL de nivel producción: extracción, calidad, transformación y carga de datos.
  </p>
</p>

<br>

---

## 📋 Tabla de Contenidos

- [Descripción](#-descripción)
- [Stack Tecnológico](#-stack-tecnológico)
- [Estructura del Proyecto](#-estructura-del-proyecto)
- [Arquitectura](#-arquitectura)
- [Quick Start](#-quick-start)
- [Cómo Probar](#-cómo-probar)
- [Dataset](#-dataset)
- [Resultados](#-resultados)
- [Roadmap](#-roadmap)
- [Autor](#-autor)

---

## 🎯 Descripción

Este proyecto implementa un **pipeline ETL completo** (Extract, Transform, Load) utilizando **Python** y **Pandas**, diseñado para ser ejecutado tanto en **Google Colab** como en un entorno local.

Está pensado como **portafolio profesional** para procesos de selección de Data Engineering, demostrando:

- Extracción desde fuentes **CSV públicas**
- **Validación de calidad** con métricas cuantificables (score 0-100)
- **Limpieza inteligente**: imputación, deduplicación, capping de outliers
- **Transformaciones de negocio** con reglas aplicadas
- **Feature engineering** para análisis downstream
- **Exportación a Parquet** con compresión Snappy
- **Código en español** con soporte bilingüe de columnas

---

## 🛠 Stack Tecnológico

| Categoría | Tecnología | Propósito |
|-----------|-----------|-----------|
| **Lenguaje** | Python 3.8+ | Procesamiento principal |
| **DataFrames** | Pandas 2.0+ | Manipulación y transformación de datos |
| **Cálculo** | NumPy | Operaciones numéricas y estadísticas |
| **Visualización** | Matplotlib + Seaborn | Dashboards de validación y calidad |
| **Almacenamiento** | Apache Parquet | Formato columnar comprimido (Snappy) |
| **Testing** | pytest + pytest-cov | Tests unitarios y cobertura |
| **Orquestación** | _Airflow / Prefect_ | *(próximo paso a producción)* |
| **Cloud** | _GCP / Azure_ | *(próximo paso a producción)* |

---

## 📁 Estructura del Proyecto

```
etl-pipeline-colab/
│
├── 📓 notebooks/
│   └── etl_pipeline.ipynb          # Notebook principal (33 celdas)
│
├── 📦 src/                         # Módulos Python reutilizables
│   ├── __init__.py
│   ├── column_mapping.py           # Mapeo español ↔ inglés
│   ├── data_quality.py             # Calidad: scoring, imputación, outliers
│   ├── generador_dataset.py        # Generación de datos sintéticos
│   └── transformations.py          # Transformaciones y reglas de negocio
│
├── 📊 data/
│   ├── raw/                        # Datos crudos (fuente original)
│   ├── curated/                    # Datos curados en Parquet
│   └── quality_reports/            # Reportes de calidad CSV
│
├── 🧪 tests/
│   └── test_etl.py                 # Suite de 17 tests unitarios
│
├── 📚 docs/
│   └── diagrama_arquitectura.drawio   # Diagrama de arquitectura
│
├── 🖼 images/                       # Diagramas e imágenes
│
├── generar_datos.py                # Script: genera 50K registros sintéticos
├── requirements.txt                # Dependencias del proyecto
├── .gitignore
└── README.md
```

---

## 🏗 Arquitectura

![Diagrama de Arquitectura ETL](images/diagrama_arquitectura.svg)

*Tambien disponible en formato editable: [`docs/diagrama_arquitectura.drawio`](docs/diagrama_arquitectura.drawio) — Abrir con [draw.io](https://app.diagrams.net)*

---

## 🚀 Quick Start

### Requisitos

- **Python 3.8+**
- **pip** (gestor de paquetes)
- **(Opcional) Google Colab** para ejecución en la nube

### 1. Clonar el repositorio

```bash
git clone https://github.com/tu-usuario/etl-pipeline-colab.git
cd etl-pipeline-colab
```

### 2. Crear entorno virtual (recomendado)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 4. Ejecutar el pipeline

El repositorio ya incluye un dataset de ejemplo (`data/raw/dataset_ejemplo.csv`) con **500 registros** para que puedas ejecutar el notebook inmediatamente:

```bash
# Opcion A: Local (Jupyter)
jupyter notebook notebooks/etl_pipeline.ipynb

# Opcion B: Google Colab (recomendado)
# Abrir en: https://colab.research.google.com/github
```

Ejecuta todas las celdas del notebook en orden.

### 5. (Opcional) Generar dataset completo

Para obtener el dataset completo con **50,100 registros** con calidad realista (nulos, duplicados, outliers):

```bash
python generar_datos.py
```

Esto crea `data/raw/datos_sinteticos.csv` (~6.2 MB) y el notebook lo detectará automáticamente como prioridad.

### 6. Verificar resultados

Los archivos generados quedan en:

```
data/
├── raw/dataset_ejemplo.csv               # 500 registros (incluido en el repo)
├── raw/datos_sinteticos.csv              # 50,100 registros (generar con python generar_datos.py)
├── curated/adult_curated_*.parquet       # Dataset curado
├── curated/adult_sample_*.parquet        # Muestra 10%
└── quality_reports/quality_report_*.csv  # Reporte de calidad
```

---

## 🧪 Cómo Probar

### Tests unitarios

El proyecto incluye **17 tests unitarios** que validan cada componente del pipeline:

```bash
# Ejecutar todos los tests
pytest tests/ -v

# Con reporte de cobertura
pytest tests/ -v --cov=src

# Solo tests de calidad de datos
pytest tests/ -k "Calidad" -v

# Solo tests de transformaciones
pytest tests/ -k "Transformaciones" -v
```

### Tests incluidos

```
TestCalidadDatos              (7 tests)
  ✅ detectar_valores_nulos
  ✅ detectar_outliers_iqr
  ✅ detectar_duplicados
  ✅ calcular_puntaje_calidad
  ✅ imputar_valores_nulos
  ✅ estandarizar_nombres
  ✅ capar_outliers

TestTransformaciones          (7 tests)
  ✅ crear_grupos_edad
  ✅ crear_caracteristicas_horas
  ✅ crear_caracteristicas_capital
  ✅ crear_objetivo_ingreso
  ✅ mapear_nivel_educacion
  ✅ aplicar_reglas_negocio
  ✅ ejecutar_todas_transformaciones

TestPipelineCompleto          (3 tests)
  ✅ pipeline_completo (inglés)
  ✅ pipeline_con_espanol
  ✅ detectar_idioma
```

### Verificar calidad de datos

```bash
python -c "
import pandas as pd
from src.data_quality import calcular_puntaje_calidad, detectar_valores_nulos

df = pd.read_csv('data/raw/datos_sinteticos.csv')
puntaje = calcular_puntaje_calidad(df)
print(f'Calidad del dataset: {puntaje[\"puntaje_calidad_general\"]}%')
"
```

---

## 📦 Dataset

**UCI Adult Census Income Dataset**

| Columna | Tipo | Descripción |
|---------|------|-------------|
| `edad` | int | Edad (17-90) |
| `tipo_empleo` | object | Tipo de empleo (8 categorías) |
| `peso_muestral` | int | Peso de muestreo |
| `educacion` | object | Nivel educativo (16 niveles) |
| `nivel_educacion` | int | Codificación numérica |
| `estado_civil` | object | Estado civil (7 categorías) |
| `ocupacion` | object | Ocupación (14 categorías) |
| `relacion` | object | Rol familiar |
| `raza` | object | Raza |
| `sexo` | object | Género |
| `ganancia_capital` | int | Ganancias de capital |
| `perdida_capital` | int | Pérdidas de capital |
| `horas_semana` | int | Horas trabajadas por semana |
| `pais_origen` | object | País de origen (41 países) |
| `ingreso` | object | Target: >50K o <=50K |

**Fuente:** [UCI Machine Learning Repository](https://archive.ics.uci.edu/ml/datasets/adult)

---

## 📈 Resultados

| Etapa | Filas | Columnas | Calidad |
|-------|-------|----------|---------|
| 🔴 Extracción | 48,842 | 15 | 85.0% |
| 🟡 Limpieza | 48,800 | 15 | 98.0% |
| 🟢 Transformación | 48,800 | 50+ | 99.0% |

### Métricas clave

| Métrica | Valor |
|---------|-------|
| Registros procesados | ~48,800 |
| Nuevas features creadas | 35+ |
| Tamaño promedio Parquet | ~3 MB (Snappy) |
| Ratio de compresión | 3.5x vs memoria |
| Tests | 17/17 ✅ |
| Tiempo total de ejecución | ~2 min (Colab) |

---

## 🗺 Roadmap

- [ ] **Orquestación**: DAG en Airflow / Prefect
- [ ] **Cloud Storage**: GCS (GCP) + BigQuery
- [ ] **Calidad**: Integración con Great Expectations
- [ ] **Distribuido**: Migración a PySpark
- [ ] **CI/CD**: GitHub Actions para tests automáticos
- [ ] **Monitoreo**: Alertas en Slack/Teams

---

## 📄 Licencia

Distribuido bajo **MIT License**. Ver [`LICENSE`](LICENSE) para más información.

---

## ✒️ Autor

**Data Engineering Portfolio**

*Proyecto construido para demostrar habilidades Senior en Data Engineering: pipelines ETL, calidad de datos, transformaciones de negocio y prácticas de producción.*

---

<p align="center">
  <sub>¿Te sirve este proyecto?</sub>
  <br>
  <a href="docs/diagrama_arquitectura.drawio"><strong>📐 Diagrama de arquitectura →</strong></a>
</p>
