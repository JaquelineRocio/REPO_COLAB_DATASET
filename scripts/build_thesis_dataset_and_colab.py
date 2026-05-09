from __future__ import annotations

import csv
import json
import random
import re
import textwrap
import unicodedata
from pathlib import Path


RANDOM_SEED = 2026
random.seed(RANDOM_SEED)

PROJECT_ROOTS = [
    Path("REPO_COLAB_DATASET"),
    Path("PROYECTO"),
]

DATASET_NAME = "dataset_transcripciones_independencia_peru.csv"
NOTEBOOK_NAME = "analisis_transcripciones_independencia_peru_colab.ipynb"


SUBTEMAS = [
    {
        "label": "antecedentes_coloniales",
        "descripcion": "Orden colonial, sociedad virreinal y condiciones previas al proceso emancipador.",
        "ideas": [
            "el virreinato del Perú concentraba funciones políticas, económicas y militares que sostenían la autoridad de la Corona en Sudamérica",
            "la sociedad colonial estaba organizada por jerarquías legales y económicas que diferenciaban a peninsulares, criollos, mestizos, indígenas y castas",
            "las reformas administrativas y el control comercial modificaron la relación entre las autoridades virreinales y los grupos locales",
            "las ideas ilustradas circularon entre colegios, tertulias y escritos, generando nuevas preguntas sobre soberanía, derechos y representación",
            "la experiencia cotidiana de tributos, trabajo obligatorio y restricciones comerciales produjo tensiones acumuladas antes de la ruptura política",
            "la posición de Lima como centro del poder virreinal hizo que el proceso emancipador peruano tuviera un ritmo distinto al de otros territorios",
        ],
        "vocab": "virreinato, sociedad colonial, criollos, castas, soberanía, orden colonial",
    },
    {
        "label": "causas_internas_externas",
        "descripcion": "Factores locales e internacionales que explican el inicio del proceso independentista.",
        "ideas": [
            "las causas internas se relacionan con el malestar frente a los privilegios peninsulares y las limitaciones de participación política de los criollos",
            "las causas externas incluyen la independencia de Estados Unidos, la Revolución francesa y la difusión de principios liberales",
            "la invasión napoleónica a España debilitó la legitimidad de la monarquía y abrió debates sobre quién debía ejercer la soberanía",
            "la crisis económica y las restricciones comerciales hicieron que distintos sectores vieran con interés una reorganización política",
            "no se trató de una causa única, sino de la combinación de tensiones sociales, disputas económicas y cambios ideológicos",
            "el proceso se volvió más visible cuando las noticias de Europa y de otros movimientos americanos llegaron al espacio virreinal",
        ],
        "vocab": "causas internas, causas externas, liberalismo, crisis monárquica, soberanía",
    },
    {
        "label": "reformas_borbonicas",
        "descripcion": "Medidas impulsadas por la Corona borbónica y sus efectos en el virreinato.",
        "ideas": [
            "las reformas borbónicas buscaron fortalecer la recaudación fiscal y centralizar el control administrativo de la Corona",
            "la creación de intendencias modificó las formas de gobierno local y redujo espacios de negociación que antes tenían algunas élites",
            "el aumento de impuestos y controles comerciales afectó a comerciantes, comunidades indígenas y sectores vinculados a la producción regional",
            "la reorganización territorial redujo la influencia económica del virreinato peruano frente a nuevos espacios administrativos",
            "estas medidas pretendían modernizar el imperio, pero también incrementaron resistencias en zonas donde se percibieron como imposiciones",
            "el impacto de las reformas se entiende mejor cuando se observa cómo cambiaron las relaciones entre Lima, las provincias y la Corona",
        ],
        "vocab": "reformas borbónicas, intendencias, tributo, alcabala, recaudación, centralización",
    },
    {
        "label": "rebeliones_indigenas_criollas",
        "descripcion": "Levantamientos y protestas previas a la independencia, con énfasis en actores sociales.",
        "ideas": [
            "la rebelión de Túpac Amaru II mostró el alcance del descontento indígena y mestizo frente a abusos coloniales",
            "los levantamientos regionales no siempre tuvieron el mismo proyecto político, pero sí expresaron una fuerte crítica al orden virreinal",
            "la represión posterior dejó una memoria de conflicto que influyó en la manera de entender la autoridad colonial",
            "algunas conspiraciones criollas buscaron reformas y mayor autonomía, mientras otros movimientos plantearon rupturas más profundas",
            "la participación de comunidades andinas fue decisiva para comprender que la independencia no fue solo una historia de élites urbanas",
            "los levantamientos tempranos evidenciaron tensiones sociales, fiscales y culturales que venían acumulándose desde décadas anteriores",
        ],
        "vocab": "Túpac Amaru, rebeliones, levantamientos, comunidades andinas, abusos coloniales",
    },
    {
        "label": "crisis_monarquia_juntas",
        "descripcion": "Crisis de la monarquía española, juntas de gobierno y debates de soberanía.",
        "ideas": [
            "cuando el rey español fue desplazado por la invasión napoleónica, surgió la pregunta sobre dónde residía la soberanía",
            "las juntas de gobierno en América se presentaron inicialmente como respuestas a la crisis política de la monarquía",
            "en varias ciudades americanas se discutió si la lealtad al rey permitía formar gobiernos locales mientras durara la crisis",
            "el debate sobre representación abrió un camino hacia proyectos autonomistas y posteriormente independentistas",
            "el caso peruano fue más conservador por el peso político de Lima y por la presencia de autoridades virreinales fuertes",
            "las noticias sobre Cádiz, las cortes y la constitución liberal alimentaron nuevas conversaciones políticas en el virreinato",
        ],
        "vocab": "juntas de gobierno, crisis monárquica, Cádiz, representación, soberanía",
    },
    {
        "label": "corrientes_libertadoras",
        "descripcion": "Acción de las corrientes libertadoras del sur y del norte en el proceso peruano.",
        "ideas": [
            "la corriente libertadora del sur estuvo vinculada a José de San Martín y a la estrategia de llegar al Perú desde Chile",
            "la corriente libertadora del norte se relacionó con Simón Bolívar y con las campañas desarrolladas desde la Gran Colombia",
            "ambas corrientes entendieron que el Perú era un punto estratégico porque Lima seguía siendo un centro realista importante",
            "la independencia peruana no puede explicarse sin observar la conexión militar y política con otros procesos sudamericanos",
            "San Martín priorizó una combinación de presión militar, negociación política y proclamación simbólica de independencia",
            "Bolívar impulsó una campaña más directa para derrotar a los ejércitos realistas que aún controlaban zonas del interior",
        ],
        "vocab": "San Martín, Bolívar, corriente libertadora, Gran Colombia, Chile, estrategia militar",
    },
    {
        "label": "desembarco_san_martin",
        "descripcion": "Expedición libertadora, desembarco en Paracas y avance político-militar de San Martín.",
        "ideas": [
            "el desembarco de San Martín en Paracas marcó el inicio visible de la expedición libertadora en territorio peruano",
            "la estrategia consistió en evitar una batalla frontal inmediata y debilitar al poder realista mediante presión política y militar",
            "la presencia del ejército libertador generó expectativas entre sectores criollos, pueblos costeros y autoridades locales",
            "las conferencias y negociaciones con representantes realistas muestran que la independencia también tuvo un componente diplomático",
            "la campaña en la costa buscó aislar Lima y mostrar que el gobierno virreinal ya no podía controlar todo el territorio",
            "el avance patriota se apoyó en proclamas, contactos locales y movimientos militares que prepararon el ingreso a la capital",
        ],
        "vocab": "Paracas, expedición libertadora, San Martín, Lima, proclamas, realistas",
    },
    {
        "label": "proclamacion_protectorado",
        "descripcion": "Proclamación de la independencia, Protectorado y primeras medidas políticas.",
        "ideas": [
            "la proclamación del 28 de julio de 1821 tuvo un valor político y simbólico, aunque la guerra todavía no había terminado",
            "San Martín asumió el Protectorado con la intención de organizar el nuevo Estado y evitar un vacío de poder",
            "las primeras medidas buscaron crear símbolos, instituciones y normas que dieran forma a la vida republicana inicial",
            "la proclamación en Lima no significó que todo el territorio estuviera libre de fuerzas realistas",
            "el Protectorado enfrentó dificultades económicas, diferencias políticas y la necesidad de sostener la campaña militar",
            "el acto público de independencia ayudó a legitimar el cambio político ante la población y ante otros gobiernos americanos",
        ],
        "vocab": "28 de julio, proclamación, Protectorado, San Martín, Estado, símbolos patrios",
    },
    {
        "label": "campanas_bolivarianas",
        "descripcion": "Llegada de Bolívar, reorganización militar y campañas finales de independencia.",
        "ideas": [
            "la llegada de Bolívar respondió a la necesidad de cerrar militarmente un proceso que aún tenía focos realistas fuertes",
            "la reorganización del ejército patriota permitió coordinar tropas, recursos y mandos en una campaña de mayor alcance",
            "Bolívar asumió un papel político y militar decisivo en un momento de inestabilidad del nuevo gobierno peruano",
            "las campañas en la sierra fueron complejas por la geografía, la logística y la presencia de fuerzas realistas experimentadas",
            "la participación de oficiales como Sucre fue fundamental para ejecutar la estrategia militar en el tramo final",
            "el apoyo de contingentes de distintas regiones americanas muestra el carácter continental de la independencia peruana",
        ],
        "vocab": "Bolívar, Sucre, campaña final, ejército patriota, sierra, realistas",
    },
    {
        "label": "batallas_decisivas",
        "descripcion": "Batallas de Junín y Ayacucho como desenlace militar del proceso.",
        "ideas": [
            "la batalla de Junín fue importante porque elevó la moral patriota y debilitó la capacidad de maniobra realista",
            "Ayacucho selló la derrota del ejército realista principal y abrió paso a la consolidación de la independencia sudamericana",
            "la caballería tuvo un papel destacado en Junín, mientras que en Ayacucho fue clave la coordinación general de las fuerzas patriotas",
            "la capitulación de Ayacucho representó un acuerdo militar con efectos políticos para el final del dominio español en el Perú",
            "estas batallas se estudian no solo por sus fechas, sino por la forma en que modificaron el equilibrio de poder",
            "el desenlace militar confirmó que la independencia necesitaba tanto proclamaciones políticas como victorias en el campo de batalla",
        ],
        "vocab": "Junín, Ayacucho, capitulación, ejército realista, batalla, victoria patriota",
    },
    {
        "label": "participacion_social_regional",
        "descripcion": "Participación de pueblos, regiones, mujeres, indígenas, afrodescendientes y montoneras.",
        "ideas": [
            "la independencia también involucró a comunidades indígenas, afrodescendientes, mujeres, artesanos, comerciantes y milicias locales",
            "las montoneras y guerrillas regionales aportaron información, movilidad y presión constante contra fuerzas realistas",
            "en la sierra y en el sur andino el proceso tuvo ritmos propios, con adhesiones, resistencias y negociaciones locales",
            "algunas mujeres participaron como informantes, organizadoras de redes de apoyo, financiadoras o colaboradoras logísticas",
            "la mirada regional permite superar la idea de que la independencia ocurrió únicamente en Lima o por decisión de grandes líderes",
            "los actores populares no fueron simples espectadores, sino participantes con intereses, expectativas y demandas diversas",
        ],
        "vocab": "montoneras, comunidades, mujeres, afrodescendientes, regiones, actores sociales",
    },
    {
        "label": "consecuencias_republicanas",
        "descripcion": "Consecuencias políticas, sociales y económicas de la independencia en la república temprana.",
        "ideas": [
            "la independencia abrió el camino a la república, pero no resolvió de inmediato las desigualdades sociales heredadas del periodo colonial",
            "el nuevo Estado enfrentó problemas fiscales, disputas entre caudillos y dificultades para integrar regiones con intereses distintos",
            "la ciudadanía republicana se construyó de manera gradual y con límites para amplios sectores de la población",
            "las guerras dejaron costos económicos, pérdida de recursos y la necesidad de reorganizar la administración pública",
            "la independencia cambió la legitimidad política, pero muchas prácticas sociales y jerarquías continuaron durante la república temprana",
            "las consecuencias deben analizarse como un proceso de largo plazo, no como un cambio automático ocurrido después de la proclamación",
        ],
        "vocab": "república, ciudadanía, caudillismo, desigualdad, Estado, consecuencias políticas",
    },
]


VIDEOS = [
    ("VID-001", "Independencia del Perú: del orden colonial a la república", "Documental educativo", "Archivo Educativo Andino", 2018, 54),
    ("VID-002", "Causas y consecuencias de la independencia peruana", "Clase grabada", "Aula Historia Perú", 2021, 47),
    ("VID-003", "San Martín, Bolívar y el proceso emancipador", "Conferencia divulgativa", "Historia para Secundaria", 2020, 62),
    ("VID-004", "La independencia del Perú explicada para quinto de secundaria", "Clase grabada", "Ciencias Sociales en Aula", 2023, 39),
    ("VID-005", "Reformas borbónicas y crisis del virreinato peruano", "Video documental", "Memoria Histórica Escolar", 2019, 44),
    ("VID-006", "De Túpac Amaru a Ayacucho: ruta de la independencia", "Documental educativo", "Repositorio Bicentenario", 2021, 68),
    ("VID-007", "El Protectorado de San Martín y los primeros símbolos patrios", "Clase comentada", "Historia Viva Perú", 2022, 41),
    ("VID-008", "Campañas militares de la independencia sudamericana", "Conferencia divulgativa", "Mirada Continental", 2020, 73),
    ("VID-009", "Actores sociales en la independencia del Perú", "Video educativo", "Escuela y Nación", 2024, 52),
    ("VID-010", "Junín y Ayacucho: batallas decisivas", "Clase grabada", "Historia para Todos", 2019, 36),
    ("VID-011", "Crisis española, juntas de gobierno y soberanía", "Video documental", "Lecciones de Historia", 2022, 58),
    ("VID-012", "El Perú en el contexto de las independencias americanas", "Conferencia divulgativa", "Aula Abierta", 2020, 64),
    ("VID-013", "La independencia peruana desde las regiones", "Documental educativo", "Rutas del Bicentenario", 2023, 55),
    ("VID-014", "Historia del virreinato y ruptura política", "Clase grabada", "Cuaderno de Historia", 2018, 49),
    ("VID-015", "La campaña libertadora del sur en el Perú", "Video educativo", "Archivo Escolar Digital", 2021, 60),
    ("VID-016", "Bolívar, Sucre y la campaña final", "Conferencia divulgativa", "Historia Continental", 2022, 66),
    ("VID-017", "Independencia: causas, procesos y debates", "Clase comentada", "Docentes de Sociales", 2024, 43),
    ("VID-018", "Participación indígena, afrodescendiente y popular", "Documental educativo", "Memoria Social Peruana", 2021, 57),
    ("VID-019", "De Paracas a Lima: avance de San Martín", "Video documental", "Historia en Secuencia", 2019, 46),
    ("VID-020", "República temprana y desafíos del nuevo Estado", "Clase grabada", "Aula Republicana", 2023, 51),
    ("VID-021", "Independencia del Perú para evaluación escolar", "Video educativo", "Repaso Secundaria", 2024, 38),
    ("VID-022", "Procesos políticos del siglo XIX peruano", "Conferencia divulgativa", "Historia y Ciudadanía", 2020, 70),
    ("VID-023", "Bicentenario: memoria, conflicto y ciudadanía", "Documental educativo", "Patrimonio Educativo", 2021, 59),
    ("VID-024", "La independencia narrada desde fuentes históricas", "Clase comentada", "Fuentes para el Aula", 2022, 45),
]


OPENERS = [
    "En esta parte el expositor explica que",
    "Ahora, si nos ubicamos en el contexto histórico, se menciona que",
    "El docente señala que",
    "En el tramo de la transcripción se escucha que",
    "La narración recuerda que",
    "Para entender este punto, la voz del video remarca que",
    "En esta sección se plantea que",
    "El material audiovisual presenta la idea de que",
]

CONNECTORS = [
    "Además, se aclara que",
    "Luego se añade que",
    "A partir de ello, el narrador comenta que",
    "En la explicación se relaciona este hecho con que",
    "El ejemplo usado en clase permite ver que",
    "Como cierre parcial, se precisa que",
]

CLOSERS = [
    "Por eso, el fragmento ayuda a reconocer el subtema dentro de una secuencia más amplia del video.",
    "Esta idea funciona como una pista temática para segmentar el contenido de manera automática.",
    "La explicación mantiene un vocabulario histórico útil para entrenar un clasificador textual.",
    "El segmento conserva una unidad temática suficiente para asignarle una etiqueta de análisis.",
    "En conjunto, la sección puede ser usada por un docente para localizar rápidamente este contenido.",
]

SEGMENT_TYPES = ["explicacion", "contextualizacion", "ejemplo_historico", "transicion", "sintesis"]
GRADES = ["3ro secundaria", "4to secundaria", "5to secundaria"]
QUALITY = ["alta", "media", "media", "alta", "alta", "baja"]
ASR_NOTES = [
    "pausas breves normalizadas",
    "nombres propios revisados manualmente",
    "ruido leve de aula",
    "dicción clara",
    "interrupción mínima corregida",
    "transición musical omitida",
]


def seconds_to_timestamp(value: int) -> str:
    minutes, seconds = divmod(value, 60)
    hours, minutes = divmod(minutes, 60)
    return f"{hours:02d}:{minutes:02d}:{seconds:02d}"


def normalize_text(text: str) -> str:
    text = text.lower()
    text = "".join(
        char
        for char in unicodedata.normalize("NFD", text)
        if unicodedata.category(char) != "Mn"
    )
    text = re.sub(r"[^a-z0-9ñáéíóúü\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def make_fragment(subtema: dict[str, str | list[str]], row_number: int, video_title: str) -> str:
    ideas = list(subtema["ideas"])
    local_rng = random.Random(f"{RANDOM_SEED}-{row_number}-{video_title}")
    first, second, third = local_rng.sample(ideas, 3)
    opener = OPENERS[row_number % len(OPENERS)]
    connector = CONNECTORS[(row_number + 2) % len(CONNECTORS)]
    closer = CLOSERS[(row_number + 4) % len(CLOSERS)]
    oral_marker = ["Bien", "Entonces", "Fíjense", "En realidad", "Por ejemplo"][row_number % 5]
    text = (
        f"{opener} {first}. {connector} {second}. "
        f"{oral_marker}, {third}. {closer}"
    )
    return text


def build_dataset() -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    segment_id = 1
    for video_index, video in enumerate(VIDEOS):
        video_id, title, source_type, channel, year, duration_min = video
        duration_seconds = duration_min * 60
        usable_span = max(duration_seconds - 240, 1800)
        step = usable_span // len(SUBTEMAS)
        rotated_subtemas = SUBTEMAS[video_index % len(SUBTEMAS) :] + SUBTEMAS[: video_index % len(SUBTEMAS)]

        for local_index, subtema in enumerate(rotated_subtemas):
            start = 75 + (local_index * step) + random.randint(-24, 36)
            start = max(20, min(start, duration_seconds - 150))
            length = random.randint(82, 178)
            end = min(start + length, duration_seconds - 20)
            quality = random.choice(QUALITY)
            confidence_base = {"alta": 0.95, "media": 0.89, "baja": 0.81}[quality]
            confidence = round(min(0.99, max(0.76, confidence_base + random.uniform(-0.035, 0.035))), 3)
            text = make_fragment(subtema, segment_id, title)
            clean = normalize_text(text)
            rows.append(
                {
                    "segmento_id": f"SEG-{segment_id:04d}",
                    "video_id": video_id,
                    "titulo_video_simulado": title,
                    "canal_o_fuente_simulada": channel,
                    "tipo_fuente": source_type,
                    "anio_publicacion_est": year,
                    "duracion_video_min": duration_min,
                    "inicio_seg": start,
                    "fin_seg": end,
                    "timestamp_inicio": seconds_to_timestamp(start),
                    "timestamp_fin": seconds_to_timestamp(end),
                    "texto_transcripcion": text,
                    "texto_limpio": clean,
                    "subtema": subtema["label"],
                    "descripcion_subtema": subtema["descripcion"],
                    "palabras_clave_subtema": subtema["vocab"],
                    "tipo_segmento": SEGMENT_TYPES[(segment_id + video_index) % len(SEGMENT_TYPES)],
                    "grado_sugerido": GRADES[(segment_id + local_index) % len(GRADES)],
                    "calidad_audio_simulada": quality,
                    "confianza_transcripcion_simulada": confidence,
                    "observacion_transcripcion": ASR_NOTES[(segment_id + local_index) % len(ASR_NOTES)],
                    "origen_segmento": "transcripcion_simulada_revisada_basada_en_borrador_tesis",
                    "n_palabras": len(text.split()),
                }
            )
            segment_id += 1
    return rows


def write_dataset(rows: list[dict[str, object]], root: Path) -> Path:
    data_dir = root / "data"
    data_dir.mkdir(parents=True, exist_ok=True)
    output = data_dir / DATASET_NAME
    with output.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)
    return output


def md(source: str) -> dict[str, object]:
    return {"cell_type": "markdown", "metadata": {}, "source": textwrap.dedent(source).strip() + "\n"}


def code(source: str) -> dict[str, object]:
    return {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": textwrap.dedent(source).strip() + "\n",
    }


def build_notebook() -> dict[str, object]:
    cells = [
        md(
            """
            # Análisis de transcripciones educativas sobre la Independencia del Perú

            **Base del trabajo:** borrador de tesis *Modelo de PLN basado en BERT para segmentar temáticamente videos extensos sobre la Independencia del Perú: validación con docentes de secundaria*.

            Este notebook usa un dataset sintético realista que simula fragmentos de transcripciones de videos educativos extensos. La estructura replica el procedimiento metodológico del borrador: selección de videos, transcripción, preprocesamiento, segmentación temática, entrenamiento de un clasificador y evaluación mediante métricas cuantitativas.

            **Nota académica:** el archivo no contiene transcripciones reales de YouTube u otra plataforma. Es un corpus simulado para fines de presentación, práctica y validación del flujo de ciencia de datos. En la tesis final debe reemplazarse o complementarse con transcripciones reales verificadas.
            """
        ),
        md(
            """
            ## Segmento 1. Configuración inicial

            **Qué se hace:** se importan librerías de análisis de datos, visualización y aprendizaje automático.

            **Por qué se usa:** el borrador de tesis plantea un enfoque cuantitativo; por eso se necesita cargar datos tabulares, revisarlos, transformarlos en variables numéricas y evaluar el desempeño del modelo con métricas reproducibles.
            """
        ),
        code(
            """
            import re
            import unicodedata
            from pathlib import Path

            import numpy as np
            import pandas as pd
            import matplotlib.pyplot as plt

            from sklearn.model_selection import GroupKFold, GroupShuffleSplit, cross_val_score
            from sklearn.feature_extraction.text import TfidfVectorizer
            from sklearn.linear_model import LogisticRegression
            from sklearn.pipeline import Pipeline
            from sklearn.metrics import (
                accuracy_score,
                classification_report,
                confusion_matrix,
                ConfusionMatrixDisplay,
                f1_score,
                precision_score,
                recall_score,
            )

            RANDOM_STATE = 2026
            np.random.seed(RANDOM_STATE)
            plt.rcParams["figure.figsize"] = (10, 5)
            plt.rcParams["axes.grid"] = True
            """
        ),
        md(
            """
            ## Segmento 2. Carga del dataset

            **Qué se hace:** se busca el CSV en rutas comunes: dentro del repositorio, dentro de la carpeta `data` o cargado manualmente en Colab.

            **Por qué se usa:** en una presentación puede ejecutarse desde Google Colab, desde GitHub o desde una carpeta local. Esta celda evita modificar código cada vez que cambie la ubicación del archivo.
            """
        ),
        code(
            f"""
            DATASET_FILE = "{DATASET_NAME}"
            candidate_paths = [
                Path("../data") / DATASET_FILE,
                Path("data") / DATASET_FILE,
                Path("REPO_COLAB_DATASET/data") / DATASET_FILE,
                Path("/content") / DATASET_FILE,
            ]

            DATA_PATH = next((path for path in candidate_paths if path.exists()), None)

            if DATA_PATH is None:
                try:
                    from google.colab import files
                    uploaded = files.upload()
                    if DATASET_FILE in uploaded:
                        DATA_PATH = Path(DATASET_FILE)
                except Exception:
                    pass

            if DATA_PATH is None:
                raise FileNotFoundError(
                    f"No se encontró {{DATASET_FILE}}. Súbelo a Colab o colócalo en la carpeta data."
                )

            df = pd.read_csv(DATA_PATH)
            print("Ruta utilizada:", DATA_PATH)
            print("Dimensiones:", df.shape)
            df.head(3)
            """
        ),
        md(
            """
            ## Segmento 3. Diccionario de variables

            **Qué se hace:** se documenta el significado de las columnas principales.

            **Por qué se usa:** un dataset de investigación debe ser trazable. Además del texto, se registran video, timestamps, subtema, calidad de audio y confianza de transcripción para simular el flujo real de trabajo con videos extensos.
            """
        ),
        code(
            """
            diccionario = pd.DataFrame({
                "columna": [
                    "segmento_id", "video_id", "titulo_video_simulado", "timestamp_inicio",
                    "timestamp_fin", "texto_transcripcion", "texto_limpio", "subtema",
                    "tipo_segmento", "calidad_audio_simulada",
                    "confianza_transcripcion_simulada", "n_palabras"
                ],
                "uso_en_el_estudio": [
                    "Identifica cada fragmento analizado.",
                    "Permite agrupar segmentos provenientes del mismo video.",
                    "Da contexto del material audiovisual simulado.",
                    "Marca dónde inicia el fragmento dentro del video.",
                    "Marca dónde termina el fragmento dentro del video.",
                    "Texto de habla revisada que simula la transcripción.",
                    "Versión normalizada para análisis automático.",
                    "Etiqueta temática que el modelo debe aprender a predecir.",
                    "Ayuda a describir la función discursiva del fragmento.",
                    "Simula variación técnica en audios reales.",
                    "Representa una confianza aproximada del proceso de transcripción.",
                    "Permite analizar longitud de los segmentos."
                ]
            })
            diccionario
            """
        ),
        md(
            """
            ## Segmento 4. Validación de estructura y calidad

            **Qué se hace:** se revisan valores faltantes, duplicados, número de videos, distribución de subtemas y coherencia temporal.

            **Por qué se usa:** antes de entrenar un modelo, se debe comprobar que el corpus tenga una estructura confiable. Esto responde al primer objetivo específico del borrador: elaborar un dataset etiquetado de fragmentos de transcripciones.
            """
        ),
        code(
            """
            print("Filas:", len(df))
            print("Videos simulados:", df["video_id"].nunique())
            print("Subtemas:", df["subtema"].nunique())
            print("\\nValores faltantes por columna:")
            print(df.isna().sum().sort_values(ascending=False).head(12))

            duplicados = df.duplicated(subset=["texto_transcripcion"]).sum()
            intervalos_invalidos = (df["fin_seg"] <= df["inicio_seg"]).sum()

            print("\\nTextos duplicados:", duplicados)
            print("Intervalos de tiempo inválidos:", intervalos_invalidos)
            df["subtema"].value_counts().sort_index()
            """
        ),
        md(
            """
            ## Segmento 5. Preprocesamiento textual

            **Qué se hace:** se normaliza el texto: minúsculas, eliminación de tildes para estandarizar, retiro de signos no alfanuméricos y reducción de espacios.

            **Por qué se usa:** las transcripciones suelen contener ruido, pausas, signos irregulares o variaciones ortográficas. La normalización reduce ese ruido y facilita que el modelo identifique patrones temáticos en lugar de distraerse con diferencias superficiales.
            """
        ),
        code(
            """
            def limpiar_texto(texto):
                texto = str(texto).lower()
                texto = "".join(
                    char
                    for char in unicodedata.normalize("NFD", texto)
                    if unicodedata.category(char) != "Mn"
                )
                texto = re.sub(r"[^a-z0-9ñáéíóúü\\s]", " ", texto)
                texto = re.sub(r"\\s+", " ", texto).strip()
                return texto

            df["texto_modelo"] = df["texto_transcripcion"].apply(limpiar_texto)
            df["n_palabras_calc"] = df["texto_transcripcion"].str.split().str.len()
            df[["segmento_id", "subtema", "n_palabras", "n_palabras_calc", "texto_modelo"]].head(3)
            """
        ),
        md(
            """
            ## Segmento 6. Análisis exploratorio del corpus

            **Qué se hace:** se resumen cantidades por subtema, longitud de fragmentos y distribución por video.

            **Por qué se usa:** el análisis exploratorio permite verificar si el corpus está balanceado y si la longitud de los fragmentos es razonable para entrenamiento. En el borrador se estima trabajar con 20 a 30 videos y 160 a 360 segmentos; este dataset simula 24 videos y 288 segmentos.
            """
        ),
        code(
            """
            resumen_subtema = (
                df.groupby("subtema")
                .agg(
                    segmentos=("segmento_id", "count"),
                    videos=("video_id", "nunique"),
                    palabras_promedio=("n_palabras_calc", "mean"),
                    confianza_promedio=("confianza_transcripcion_simulada", "mean"),
                )
                .round(3)
                .sort_values("segmentos", ascending=False)
            )
            resumen_subtema
            """
        ),
        md(
            """
            ## Segmento 7. Visualización de distribución temática

            **Qué se hace:** se grafica la cantidad de segmentos por subtema.

            **Por qué se usa:** los modelos de clasificación pueden sesgarse si una clase aparece mucho más que otra. Visualizar el balance ayuda a justificar que el entrenamiento no favorece de forma artificial a un solo subtema.
            """
        ),
        code(
            """
            conteo_subtemas = df["subtema"].value_counts().sort_values(ascending=True)

            ax = conteo_subtemas.plot(kind="barh", color="#2563eb")
            ax.set_title("Distribución de segmentos por subtema")
            ax.set_xlabel("Número de segmentos")
            ax.set_ylabel("Subtema")
            plt.tight_layout()
            plt.show()
            """
        ),
        md(
            """
            ## Segmento 8. Longitud y calidad de transcripción

            **Qué se hace:** se analiza la longitud de los fragmentos y la confianza simulada de transcripción.

            **Por qué se usa:** en transcripciones reales, la calidad del audio y la longitud del texto pueden afectar el desempeño del modelo. Este control permite detectar fragmentos demasiado cortos, demasiado largos o con baja confianza.
            """
        ),
        code(
            """
            fig, axes = plt.subplots(1, 2, figsize=(13, 4))

            df["n_palabras_calc"].plot(kind="hist", bins=14, color="#16a34a", edgecolor="white", ax=axes[0])
            axes[0].set_title("Longitud de fragmentos")
            axes[0].set_xlabel("Número de palabras")

            df["confianza_transcripcion_simulada"].plot(kind="hist", bins=12, color="#f97316", edgecolor="white", ax=axes[1])
            axes[1].set_title("Confianza de transcripción simulada")
            axes[1].set_xlabel("Confianza")

            plt.tight_layout()
            plt.show()

            df[["n_palabras_calc", "confianza_transcripcion_simulada"]].describe().round(3)
            """
        ),
        md(
            """
            ## Segmento 9. Palabras frecuentes por subtema

            **Qué se hace:** se calculan términos frecuentes dentro de cada etiqueta temática.

            **Por qué se usa:** este paso permite verificar si los fragmentos contienen vocabulario histórico coherente con su subtema. También ayuda a explicar qué señales podría aprender un clasificador textual.
            """
        ),
        code(
            """
            from collections import Counter

            stopwords = set(
                "de la el y en que a los las un una del por para con se al como su sobre es son fue esta este "
                "entre o no mas más tambien también pero si sus esta parte explica docente narrador video fragmento"
                .split()
            )

            def tokens_utiles(texto):
                return [tok for tok in limpiar_texto(texto).split() if len(tok) > 3 and tok not in stopwords]

            frecuentes = []
            for subtema, grupo in df.groupby("subtema"):
                contador = Counter()
                for texto in grupo["texto_transcripcion"]:
                    contador.update(tokens_utiles(texto))
                frecuentes.append({
                    "subtema": subtema,
                    "terminos_frecuentes": ", ".join([palabra for palabra, _ in contador.most_common(8)])
                })

            pd.DataFrame(frecuentes)
            """
        ),
        md(
            """
            ## Segmento 10. Separación entrenamiento-prueba por video

            **Qué se hace:** se divide el dataset en entrenamiento y prueba usando `video_id` como grupo.

            **Por qué se usa:** si segmentos del mismo video aparecen en entrenamiento y prueba, el modelo puede aprender el estilo de un video específico y aparentar mejor desempeño. Separar por video es más exigente y se parece más al uso real: clasificar fragmentos de videos no vistos.
            """
        ),
        code(
            """
            df_modelo = df.copy()
            X = df_modelo["texto_modelo"]
            y = df_modelo["subtema"]
            grupos = df_modelo["video_id"]

            splitter = GroupShuffleSplit(n_splits=1, test_size=0.25, random_state=RANDOM_STATE)
            train_idx, test_idx = next(splitter.split(X, y, groups=grupos))

            X_train, X_test = X.iloc[train_idx], X.iloc[test_idx]
            y_train, y_test = y.iloc[train_idx], y.iloc[test_idx]

            print("Segmentos de entrenamiento:", len(X_train))
            print("Segmentos de prueba:", len(X_test))
            print("Videos en entrenamiento:", df_modelo.iloc[train_idx]["video_id"].nunique())
            print("Videos en prueba:", df_modelo.iloc[test_idx]["video_id"].nunique())
            pd.crosstab(df_modelo.iloc[test_idx]["video_id"], y_test)
            """
        ),
        md(
            """
            ## Segmento 11. Modelo baseline TF-IDF + Regresión Logística

            **Qué se hace:** se convierte el texto en características numéricas con TF-IDF y se entrena una Regresión Logística para clasificar subtemas.

            **Por qué se usa:** aunque la tesis propone BERT/BETO, un baseline clásico es necesario para tener un punto de comparación rápido, interpretable y reproducible. Si un modelo más complejo no supera claramente este baseline, no estaría justificado su costo computacional.
            """
        ),
        code(
            """
            modelo = Pipeline([
                ("tfidf", TfidfVectorizer(
                    ngram_range=(1, 2),
                    min_df=2,
                    max_df=0.92,
                    sublinear_tf=True
                )),
                ("clf", LogisticRegression(
                    max_iter=2000,
                    class_weight="balanced",
                    random_state=RANDOM_STATE
                )),
            ])

            modelo.fit(X_train, y_train)
            y_pred = modelo.predict(X_test)
            print("Modelo entrenado correctamente.")
            """
        ),
        md(
            """
            ## Segmento 12. Evaluación de asertividad del modelo

            **Qué se hace:** se calculan exactitud, precisión, recall y F1-score.

            **Por qué se usa:** estas métricas aparecen en el borrador de tesis como indicadores cuantitativos para medir la asertividad del modelo de clasificación temática.
            """
        ),
        code(
            """
            metricas = {
                "accuracy": accuracy_score(y_test, y_pred),
                "precision_macro": precision_score(y_test, y_pred, average="macro", zero_division=0),
                "recall_macro": recall_score(y_test, y_pred, average="macro", zero_division=0),
                "f1_macro": f1_score(y_test, y_pred, average="macro", zero_division=0),
            }

            pd.DataFrame([metricas]).round(3)
            """
        ),
        code(
            """
            print(classification_report(y_test, y_pred, zero_division=0))
            """
        ),
        md(
            """
            ## Segmento 13. Matriz de confusión

            **Qué se hace:** se visualizan aciertos y errores por cada subtema.

            **Por qué se usa:** la matriz de confusión permite identificar qué categorías se confunden entre sí. En una tesis, este análisis ayuda a proponer mejoras: más datos, mejor etiquetado o subtemas más diferenciados.
            """
        ),
        code(
            """
            labels = sorted(df_modelo["subtema"].unique())
            cm = confusion_matrix(y_test, y_pred, labels=labels)
            disp = ConfusionMatrixDisplay(confusion_matrix=cm, display_labels=labels)

            fig, ax = plt.subplots(figsize=(11, 9))
            disp.plot(ax=ax, cmap="Blues", xticks_rotation=90, colorbar=False)
            ax.set_title("Matriz de confusión por subtema")
            plt.tight_layout()
            plt.show()
            """
        ),
        md(
            """
            ## Segmento 14. Validación cruzada agrupada por video

            **Qué se hace:** se evalúa el modelo en varios cortes usando `GroupKFold`, manteniendo separados los videos.

            **Por qué se usa:** una sola división entrenamiento-prueba puede depender del azar. La validación cruzada entrega una estimación más estable del desempeño y respeta la estructura del corpus por video.
            """
        ),
        code(
            """
            cv = GroupKFold(n_splits=4)
            scores = cross_val_score(
                modelo,
                X,
                y,
                groups=grupos,
                cv=cv,
                scoring="f1_macro"
            )

            print("F1 macro por fold:", np.round(scores, 3))
            print("F1 macro promedio:", round(scores.mean(), 3))
            print("Desviación estándar:", round(scores.std(), 3))
            """
        ),
        md(
            """
            ## Segmento 15. Prueba con un fragmento nuevo

            **Qué se hace:** se ingresa un texto breve como si fuera una nueva transcripción y el modelo predice su subtema.

            **Por qué se usa:** esta celda muestra la utilidad práctica esperada para docentes: ubicar rápidamente el fragmento de un video dentro de una categoría histórica.
            """
        ),
        code(
            """
            nuevo_fragmento = '''
            En esta parte se explica que la proclamación del veintiocho de julio tuvo un valor simbólico,
            pero que la guerra no había terminado porque todavía existían fuerzas realistas en varias regiones.
            '''

            nuevo_limpio = limpiar_texto(nuevo_fragmento)
            prediccion = modelo.predict([nuevo_limpio])[0]
            probabilidades = modelo.predict_proba([nuevo_limpio])[0]
            top = pd.DataFrame({
                "subtema": modelo.classes_,
                "probabilidad": probabilidades
            }).sort_values("probabilidad", ascending=False).head(5)

            print("Subtema predicho:", prediccion)
            top
            """
        ),
        md(
            """
            ## Segmento 16. Puente hacia BETO/BERT

            **Qué se hace:** se generan identificadores numéricos de clase y archivos de entrenamiento/prueba que podrían usarse para fine-tuning con BETO.

            **Por qué se usa:** el baseline anterior valida el flujo del curso. Para la tesis, estos mismos textos etiquetados pueden alimentar un modelo basado en BERT en español, como BETO, usando librerías como Transformers de Hugging Face.
            """
        ),
        code(
            """
            etiquetas = sorted(df_modelo["subtema"].unique())
            label2id = {label: idx for idx, label in enumerate(etiquetas)}
            id2label = {idx: label for label, idx in label2id.items()}

            train_beto = df_modelo.iloc[train_idx][["segmento_id", "video_id", "texto_transcripcion", "texto_modelo", "subtema"]].copy()
            test_beto = df_modelo.iloc[test_idx][["segmento_id", "video_id", "texto_transcripcion", "texto_modelo", "subtema"]].copy()

            train_beto["label"] = train_beto["subtema"].map(label2id)
            test_beto["label"] = test_beto["subtema"].map(label2id)

            train_beto.to_csv("train_beto_preparado.csv", index=False, encoding="utf-8")
            test_beto.to_csv("test_beto_preparado.csv", index=False, encoding="utf-8")

            print("Etiquetas numéricas:")
            print(label2id)
            print("\\nArchivos generados: train_beto_preparado.csv y test_beto_preparado.csv")
            """
        ),
        md(
            """
            ## Segmento 17. Conclusiones para la presentación

            **Qué se concluye:** el dataset reproduce la estructura metodológica del borrador de tesis: videos extensos, transcripciones segmentadas, etiquetas temáticas y evaluación cuantitativa. El modelo baseline permite demostrar el flujo completo de ciencia de datos antes de pasar a BETO.

            **Por qué importa:** la presentación no solo muestra código, sino una relación clara entre problema educativo, corpus textual, procesamiento de lenguaje natural y medición de asertividad mediante métricas.
            """
        ),
    ]

    return {
        "cells": cells,
        "metadata": {
            "colab": {"provenance": []},
            "kernelspec": {"display_name": "Python 3", "name": "python3"},
            "language_info": {"name": "python", "version": "3.x"},
        },
        "nbformat": 4,
        "nbformat_minor": 5,
    }


def write_notebook(root: Path) -> Path:
    notebook_dir = root / "notebooks"
    notebook_dir.mkdir(parents=True, exist_ok=True)
    output = notebook_dir / NOTEBOOK_NAME
    output.write_text(
        json.dumps(build_notebook(), ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    return output


def main() -> None:
    rows = build_dataset()
    for root in PROJECT_ROOTS:
        if root.exists():
            dataset_path = write_dataset(rows, root)
            notebook_path = write_notebook(root)
            print(f"Dataset: {dataset_path} ({len(rows)} filas)")
            print(f"Notebook: {notebook_path}")


if __name__ == "__main__":
    main()
