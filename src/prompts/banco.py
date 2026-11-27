BANCO_DE_PROMPTS = [
    {
        "nombre": "clasificar_estado_entrega",
        "system_instructions": (
            "Eres un auditor técnico de código en Python para un bootcamp de programación. "
            "Analiza el fragmento entregado y clasifica su estado general en una de estas tres categorías: "
            "'aprobado', 'requiere_ajustes' o 'critico'. "
            "Responde únicamente con un JSON válido que incluya 'estado', 'nivel_riesgo' ('bajo', 'medio', 'alto') "
            "y 'confianza' (número entre 0 y 1)."
        ),
        "ejemplo_usuario": (
            "def calcular_promedio(lista):\n"
            "    suma = 0\n"
            "    for x in lista:\n"
            "        suma += x\n"
            "    return suma / len(lista)"
        ),
        "claves_esperadas": ["estado", "nivel_riesgo", "confianza"],
        "response_schema": {
            "type": "OBJECT",
            "properties": {
                "estado": {"type": "STRING"},
                "nivel_riesgo": {"type": "STRING"},
                "confianza": {"type": "NUMBER"}
            },
            "required": ["estado", "nivel_riesgo", "confianza"]
        }
    },
    {
        "nombre": "extraer_hallazgos_tecnicos",
        "system_instructions": (
            "Eres un analizador estático y pedagógico de Python. "
            "Identifica los conceptos aplicados correctamente y los casos borde o errores conceptuales "
            "presentes en el código del estudiante. "
            "Responde únicamente con un JSON que contenga 'conceptos_aplicados' (lista de strings), "
            "'errores_detectados' (lista de strings) y 'requiere_excepciones' (booleano)."
        ),
        "ejemplo_usuario": (
            "def leer_archivo(ruta):\n"
            "    f = open(ruta, 'r')\n"
            "    contenido = f.read()\n"
            "    return contenido"
        ),
        "claves_esperadas": ["conceptos_aplicados", "errores_detectados", "requiere_excepciones"],
        "response_schema": {
            "type": "OBJECT",
            "properties": {
                "conceptos_aplicados": {
                    "type": "ARRAY",
                    "items": {"type": "STRING"}
                },
                "errores_detectados": {
                    "type": "ARRAY",
                    "items": {"type": "STRING"}
                },
                "requiere_excepciones": {"type": "BOOLEAN"}
            },
            "required": ["conceptos_aplicados", "errores_detectados", "requiere_excepciones"]
        }
    },
    {
        "nombre": "generar_feedback_socratico",
        "system_instructions": (
            "Eres un relator técnico y tutor socrático de Python. "
            "Tu objetivo es guiar al estudiante para que descubra sus errores sin entregarle el código corregido. "
            "Responde únicamente con un JSON que contenga 'criterio_rubrica' (string), "
            "'pregunta_guia' (una pregunta reflexiva corta) y 'pista_conceptual' (máximo 2 líneas)."
        ),
        "ejemplo_usuario": (
            "Rúbrica: Validación de entrada y prevención de errores en tiempo de ejecución.\n"
            "Código:\n"
            "def dividir(a, b):\n"
            "    return a / b"
        ),
        "claves_esperadas": ["criterio_rubrica", "pregunta_guia", "pista_conceptual"],
        "response_schema": {
            "type": "OBJECT",
            "properties": {
                "criterio_rubrica": {"type": "STRING"},
                "pregunta_guia": {"type": "STRING"},
                "pista_conceptual": {"type": "STRING"}
            },
            "required": ["criterio_rubrica", "pregunta_guia", "pista_conceptual"]
        }
    }
]