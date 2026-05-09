# Clasificación temática de fragmentos educativos sobre la Independencia del Perú

Repositorio del proyecto del curso **Programación para Ciencia de Datos**.

El objetivo es aplicar programación para ciencia de datos a un conjunto de fragmentos textuales relacionados con la Independencia del Perú. El proyecto incluye un dataset curado y un notebook de Google Colab para realizar análisis exploratorio, visualizaciones y una primera clasificación automática de subtemas históricos.

## Contenido del repositorio

```text
.
├── data/
│   └── dataset_independencia_peru.csv
├── notebooks/
│   └── analisis_independencia_peru.ipynb
├── README.md
├── requirements.txt
└── .gitignore
```

## Dataset

El archivo `data/dataset_independencia_peru.csv` contiene **200 fragmentos** organizados en **8 subtemas históricos**:

| Subtema | Registros |
|---|---:|
| antecedentes | 25 |
| causas | 25 |
| reformas_borbonicas | 25 |
| rebeliones | 25 |
| corrientes_libertadoras | 25 |
| proclamacion | 25 |
| batallas | 25 |
| consecuencias | 25 |

Columnas del dataset:

| Columna | Descripción |
|---|---|
| `id` | Identificador único del fragmento |
| `fragmento` | Texto educativo analizado |
| `subtema` | Etiqueta temática del fragmento |
| `fuente_referencial` | Referencia general usada para curar el contenido |
| `tipo_fragmento` | Tipo de registro del dataset |
| `n_palabras` | Número de palabras del fragmento |

> Nota: este dataset es una primera versión curada para fines académicos. No debe presentarse como transcripción automática real de videos de YouTube. Sirve como base inicial para desarrollar el flujo de análisis de datos y luego puede reemplazarse por transcripciones reales validadas.

## Notebook de Colab

El notebook principal es:

```text
notebooks/analisis_independencia_peru.ipynb
```

Incluye:

- Carga del dataset con `pandas`.
- Revisión de dimensiones, columnas y datos faltantes.
- Estadística descriptiva de los fragmentos.
- Visualización de distribución por subtema.
- Análisis de longitud de textos.
- Palabras frecuentes por subtema.
- Modelo baseline de clasificación textual con TF-IDF y Regresión Logística.
- Métricas de evaluación: accuracy, precision, recall y F1-score.
- Matriz de confusión.

## Cómo usar en Google Colab

1. Subir este repositorio a GitHub.
2. Abrir Google Colab.
3. Seleccionar **File > Open notebook > GitHub**.
4. Pegar la URL del repositorio.
5. Abrir `notebooks/analisis_independencia_peru.ipynb`.
6. Ejecutar las celdas en orden.

Si se ejecuta el notebook fuera de GitHub, subir manualmente el archivo:

```text
data/dataset_independencia_peru.csv
```

## Instalación local opcional

```bash
pip install -r requirements.txt
```

## Próximos pasos

- Recolectar transcripciones reales de videos educativos.
- Etiquetar fragmentos con apoyo de docentes o expertos.
- Comparar el baseline TF-IDF con modelos basados en BERT/BETO.
- Ampliar el dataset y validar resultados con métricas más robustas.

## Autora

Jaqueline Rocio Ramos Vargas
