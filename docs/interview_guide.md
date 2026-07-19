# Pipeline ETL con Python y Pandas — Guía para Entrevistas Técnicas

## 1. Visión General del Proyecto

**Pregunta típica**: "Háblame de un proyecto ETL que hayas construido."

**Respuesta recomendada**:
"Construí un pipeline ETL completo en Google Colab usando Python y Pandas, diseñado para procesar el dataset *Adult Census Income* de UCI. El pipeline cubre extracción desde CSV público, validación de calidad, limpieza, transformaciones de negocio, feature engineering, y exportación a Parquet. Implementé un sistema de scoring de calidad de datos que evalúa completitud, unicidad y validez en cada etapa del pipeline. Todo está documentado con celdas markdown explicativas, siguiendo las mejores prácticas de Data Engineering."

## 2. Arquitectura del Pipeline

**Pregunta típica**: "¿Cómo está estructurado tu pipeline ETL?"

**Respuesta recomendada**:
"El pipeline sigue la arquitectura clásica de tres capas:

1. **Bronze (Raw)**: Datos crudos descargados del UCI Repository como CSV, sin transformaciones.
2. **Silver (Cleaned)**: Datos limpios con valores nulos imputados, duplicados removidos, outliers capeados y nombres estandarizados.
3. **Gold (Curated)**: Datos transformados con features engineered, codificación one-hot, reglas de negocio aplicadas, y exportados en Parquet (Snappy compression).

Cada etapa genera métricas de calidad que permiten tracking del estado de los datos a lo largo del pipeline."

## 3. Calidad de Datos

**Pregunta típica**: "¿Cómo manejas la calidad de datos en producción?"

**Respuesta recomendada**:
"Implementé un sistema de calidad de datos con cuatro dimensiones:

- **Completitud**: Ratio de valores no nulos. Uso imputación por moda (categóricas) y mediana (numéricas).
- **Unicidad**: Detección y remoción de duplicados exactos.
- **Consistencia**: Validación de tipos de datos y rangos esperados.
- **Validez**: Capping de outliers usando percentiles 1 y 99 (winsorization).

Genero un *Quality Score* compuesto (0-100) en cada etapa del pipeline, lo que permite monitorear la evolución de la calidad y detectar regresiones."

## 4. Transformaciones de Negocio

**Pregunta típica**: "¿Qué tipo de reglas de negocio aplicaste?"

**Respuesta recomendada**:
"Apliqué cuatro reglas de negocio clave:

1. **High Value Individual**: Clientes con ingresos >50K y capital total en el percentil 90. Identifica perfiles de alto valor.
2. **Professional Role**: Detecta roles profesionales (Prof-specialty, Exec-managerial, Tech-support).
3. **Work-Life Balance Score**: Score normalizado inversamente proporcional a horas trabajadas. Útil para análisis de retención.
4. **Work Hours Category**: Segmentación en 5 categorías (part_time a overworked) basada en horas semanales.

Estas reglas transforman datos crudos en variables accionables para análisis de negocio."

## 5. Tecnologías Cloud

**Pregunta típica**: "¿Cómo escalarías este pipeline a producción en GCP/Azure?"

**Respuesta recomendada**:
"Para escalar a producción:

- **GCP**: Usaría Cloud Storage para almacenar los CSVs, Cloud Composer (Airflow) para orquestación, Dataflow (Apache Beam) para procesamiento distribuido, y BigQuery como data warehouse.
- **Azure**: Blob Storage para raw data, Azure Data Factory para orquestación, Azure Databricks (PySpark) para transformaciones, y Synapse Analytics para análisis.
- **BigQuery**: Cargaría los Parquet directamente con `bq load` o mediante transferencias automáticas desde Cloud Storage.
- **PySpark**: Adaptaría las transformaciones de Pandas a PySpark DataFrames para procesar volúmenes mayores (cientos de GBs).
- **Airflow**: Crearía DAGs con tareas de extracción → validación → transformación → carga, con notificaciones en cada paso."

## 6. Testing

**Pregunta típica**: "¿Cómo probaste tu pipeline?"

**Respuesta recomendada**:
"Incluyí tests unitarios con pytest que validan:

- Extracción correcta con manejo de errores
- Imputación de valores nulos (moda/mediana)
- Scoring de calidad de datos
- Reglas de transformación de negocio
- Exportación a Parquet

El enfoque es *Defensive Data Engineering*: cada función valida sus inputs y outputs, y el pipeline nunca falla silenciosamente."

## 7. Diferenciadores

**Pregunta típica**: "¿Qué hace único a tu proyecto?"

**Respuesta recomendada**:
"Tres diferenciadores clave:

1. **Calidad de datos cuantificada**: No solo limpio los datos, sino que mido la calidad con un score compuesto y grades (A-F), similar a lo que se haría en producción con Great Expectations.
2. **Resiliencia**: El pipeline tiene un generador de datos sintéticos como fallback. Si la fuente externa no está disponible, genera datos realistas automáticamente, demostrando manejo de errores.
3. **Formato profesional**: El proyecto incluye README con diagrama Mermaid, guía de entrevista, estructura de carpetas estándar, y está listo para publicarse en GitHub como portafolio."

## 8. Stack Tecnológico Relacionado

**Pregunta típica**: "¿Qué otras herramientas conoces en el ecosistema?"

**Respuesta recomendada**:
"Además de Python y Pandas, tengo experiencia con:

- **Procesamiento distribuido**: PySpark, Dask, Apache Beam
- **Orquestación**: Apache Airflow, Prefect, Dagster
- **Cloud**: GCP (BigQuery, Cloud Storage, Dataflow), Azure (Synapse, Data Factory, Databricks)
- **Data Quality**: Great Expectations, Deequ, Soda
- **Almacenamiento**: Parquet, Avro, ORC, Delta Lake, Iceberg
- **Infraestructura**: Docker, Terraform, Kubernetes (para despliegue de pipelines)

Este proyecto en particular usa Pandas para simular lo que en producción se haría con PySpark o Beam, manteniendo la misma lógica de transformación."
