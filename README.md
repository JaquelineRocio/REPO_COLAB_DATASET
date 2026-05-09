# Clasificación temática de transcripciones educativas sobre la Independencia del Perú

Proyecto del curso **Programación para Ciencia de Datos**, basado en el borrador de tesis:

**Modelo de PLN basado en BERT para segmentar temáticamente videos extensos sobre la Independencia del Perú: validación con docentes de secundaria**.

## Propósito

El trabajo convierte el planteamiento de tesis en un flujo reproducible de ciencia de datos. Se simula un corpus de transcripciones de videos educativos extensos sobre la Independencia del Perú, se segmenta por subtemas históricos y se entrena un clasificador textual para medir su asertividad mediante métricas cuantitativas.

## Entregables principales

```text
.
├── data/
│   └── dataset_transcripciones_independencia_peru.csv
├── notebooks/
│   └── analisis_transcripciones_independencia_peru_colab.ipynb
├── scripts/
│   └── build_thesis_dataset_and_colab.py
├── README.md
└── requirements.txt
```

## Dataset

El archivo `data/dataset_transcripciones_independencia_peru.csv` contiene **288 segmentos** simulados como transcripciones revisadas, distribuidos en **24 videos educativos extensos simulados** y **12 subtemas históricos**.

Esta cantidad respeta el rango metodológico del borrador de tesis: 20 a 30 videos y 160 a 360 fragmentos.

| Subtema | Registros |
|---|---:|
| antecedentes_coloniales | 24 |
| causas_internas_externas | 24 |
| reformas_borbonicas | 24 |
| rebeliones_indigenas_criollas | 24 |
| crisis_monarquia_juntas | 24 |
| corrientes_libertadoras | 24 |
| desembarco_san_martin | 24 |
| proclamacion_protectorado | 24 |
| campanas_bolivarianas | 24 |
| batallas_decisivas | 24 |
| participacion_social_regional | 24 |
| consecuencias_republicanas | 24 |

Columnas destacadas:

| Columna | Descripción |
|---|---|
| `segmento_id` | Identificador único del fragmento. |
| `video_id` | Identificador del video simulado de origen. |
| `titulo_video_simulado` | Título educativo referencial del video. |
| `timestamp_inicio`, `timestamp_fin` | Ubicación temporal simulada del fragmento. |
| `texto_transcripcion` | Texto con estilo de habla revisada, como si proviniera de una transcripción. |
| `texto_limpio` | Versión normalizada para procesamiento automático. |
| `subtema` | Etiqueta temática a predecir. |
| `calidad_audio_simulada` | Calidad aproximada del audio: alta, media o baja. |
| `confianza_transcripcion_simulada` | Confianza estimada de la transcripción. |
| `origen_segmento` | Indica que el segmento es una transcripción simulada basada en el borrador. |

> Nota académica: el corpus es sintético realista. Sirve para presentación, práctica y validación del flujo metodológico. En la tesis final debe reemplazarse o complementarse con transcripciones reales verificadas.

## Notebook de Colab

El notebook principal es:

```text
notebooks/analisis_transcripciones_independencia_peru_colab.ipynb
```

Incluye segmentos explicados con el **qué se hace** y el **por qué se usa**:

- Configuración inicial.
- Carga flexible del dataset en Colab o local.
- Diccionario de variables.
- Validación de estructura y calidad.
- Preprocesamiento textual.
- Análisis exploratorio.
- Visualizaciones de distribución temática, longitud y confianza de transcripción.
- Palabras frecuentes por subtema.
- Separación entrenamiento-prueba por `video_id` para evitar fuga de información.
- Modelo baseline con TF-IDF y Regresión Logística.
- Métricas: accuracy, precision, recall y F1-score.
- Matriz de confusión.
- Validación cruzada agrupada por video.
- Prueba con un fragmento nuevo.
- Preparación de archivos para un futuro fine-tuning con BETO/BERT.

## Cómo usar en Google Colab

1. Subir este repositorio a GitHub o cargar manualmente el CSV.
2. Abrir Google Colab.
3. Seleccionar **File > Open notebook > GitHub** si el repositorio está en GitHub.
4. Abrir `notebooks/analisis_transcripciones_independencia_peru_colab.ipynb`.
5. Ejecutar las celdas en orden.

Si se ejecuta sin GitHub, subir manualmente:

```text
data/dataset_transcripciones_independencia_peru.csv
```

## Instalación local opcional

```bash
pip install -r requirements.txt
```

## Regenerar artefactos

El dataset y el notebook se pueden regenerar con:

```bash
python scripts/build_thesis_dataset_and_colab.py
```

## Autora

Jaqueline Rocio Ramos Vargas
