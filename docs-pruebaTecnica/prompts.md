# Prompts versionados

Este proyecto utiliza únicamente dos prompts versionados en runtime:


prompts/
├── copywriter.md
├── reviewer.md
└── README.md


La decisión de mantener únicamente dos prompts fue de forma voluntaria

El objetivo del reto no era construir una arquitectura compleja sino una solución simple, defendible y capaz de cumplir los entregables obligatorios del Track C

## Prompt 1: copywriter.md

**Agente:** Copywriter + ImagePromptWriter

**Modelo:** GPT-4.1 Mini

**Versión:** v1

**Token budget aprox:** 2.200 input / 900 output

**Usado en:** `pipeline.py -> copywriter()`

### Responsabilidad

Generar:

* LinkedIn Post
* Email Outbound (A/B/C)
* WhatsApp
* Meta Ad
* Landing Hook
* Image Prompt

en una sola llamada al modelo

### Por qué así

Inicialmente se consideró separar:

* Copywriter
* ImagePromptWriter
* FormatPublisher

en prompts distintos

Se descartó porque:

* aumentaba llamadas LLM
* aumentaba costo
* aumentaba latencia
* no aportaba valor adicional para la evaluación

La generación del image prompt reutiliza el mismo contexto del brief sin costo extra

### Fuente de entrenamiento

El prompt fue construido utilizando:

* docs/BRAND_VOICE.md
* data/track-c-pieces/good_pieces.json
* data/track-c-pieces/briefs.json

### Iteraciones realizadas

v1:

* Eliminación explícita de em-dashes
* Inclusión de forbidden_keywords por brief
* Inclusión de legal_constraints
* Inclusión de ejemplos reales de Loggro
* Generación estructurada en JSON


## Prompt 2: reviewer.md

**Agente:** BrandVoiceReviewer

**Modelo:** GPT-4.1 Mini

**Versión:** v1

**Token budget aprox:** 800 input / 400 output

**Usado en:** `pipeline.py -> reviewer()`

### Responsabilidad

Evaluar piezas generadas y determinar:

* pass/fail
* score
* violations
* feedback

### Por qué así

El reviewer funciona como segunda capa de validación.

La primera capa es determinística en Python:

* em-dashes
* palabras prohibidas
* forbidden_keywords

La segunda capa usa LLM para detectar:

* tone mismatch
* PII leak
* DIAN compliance
* unsupported claims
* competitor mock
* CTA inválido

### Fuente de entrenamiento

El prompt fue construido utilizando:

* docs/BRAND_VOICE.md
* data/track-c-pieces/good_pieces.json
* data/track-c-pieces/bad_pieces.json

### Iteraciones realizadas

v1:

* definición de 9 violation types
* definición de score 1-10
* threshold score >= 7
* salida JSON estructurada
* ejemplos positivos y negativos


# Decisión de arquitectura

No se crearon prompts adicionales para:

* FormatPublisher
* ImagePromptWriter
* Routing Agent
* Planner Agent

porque no aumentaban significativamente la evaluación del reto

Se priorizó:

* menos complejidad
* menos costo
* menos tokens
* menos archivos
* mayor facilidad de sustentación

sobre una arquitectura multiagente más sofisticada
