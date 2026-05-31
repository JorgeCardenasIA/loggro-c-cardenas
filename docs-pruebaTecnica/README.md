# VE-1770 - Track C: Generador de Piezas de Marketing

## Resumen

Solución para el Track C del reto VE-1770 de Loggro

El sistema recibe un brief de campaña y genera piezas multi-canal alineadas con el brand voice de Loggro

Además incorpora un reviewer que evalúa las piezas generadas y bloquea contenido que incumpla reglas de tono, compliance o restricciones del brief

La solución prioriza simplicidad, mantenibilidad y facilidad de sustentación sobre complejidad arquitectónica


# Escenario elegido

Track C - Generador de Piezas de Marketing


# Arquitectura

Se implementó una arquitectura mínima viable basada en un único pipeline

```text
Brief
  ↓
Copywriter
  ↓
Reviewer
  ↓
Outputs JSON
```

Componentes:

### Copywriter

Genera:

* LinkedIn Post
* Email Outbound
* WhatsApp
* Meta Ad
* Landing Hook
* Image Prompt

utilizando un único prompt versionado

### Reviewer

Evalúa:

* Brand Voice
* Compliance
* Tone Match
* PII
* Unsupported Claims
* DIAN Compliance
* CTA Quality

y devuelve:

* pass / fail
* score
* violations
* feedback

---

# Archivos principales

```text
pipeline.py

prompts/
├── copywriter.md
├── reviewer.md
└── README.md

outputs/
├── BRIEF-001.json
├── BRIEF-002.json
├── BRIEF-003.json

docs/
├── parte-a.md
├── AI_AUDIT_LOG.md
└── AI_STACK.md
```

---

# Cómo ejecutar

Instalar dependencias:

```bash
pip install openai python-dotenv
```

Ejecutar:

```bash
python pipeline.py
```

Los resultados se generan en:

```text
outputs/
```

---

# Decisiones de no-build

Durante el reto se descartaron varias funcionalidades deliberadamente

## No HubSpot API

El brief solicita piezas listas para publicar

No exige integración real con HubSpot


## No Frontend

No aporta valor directo a la evaluación


## No Base de Datos

Los tres briefs pueden persistirse como JSON


## No Docker

No era necesario para demostrar la solución


## No Scheduler

El pipeline corre bajo demanda


## No Generación de Imágenes

El brief solicita image prompts para Midjourney/DALL-E

No solicita imágenes renderizadas


# Prompts Versionados

Se utilizaron únicamente dos prompts

## copywriter.md

Responsable de:

* LinkedIn
* Email
* WhatsApp
* Meta
* Landing Hook
* Image Prompt


## reviewer.md

Responsable de:

* Evaluación semántica
* Compliance
* Brand Voice
* Score
* Violations


# Ejemplo de pieza rechazada

Durante las pruebas el reviewer rechazó una pieza de BRIEF-003

Violaciones detectadas:

* pii_leak
* tone_mismatch_audience

Resultado:

```json
{
  "pass": false,
  "score": 3
}
```

Feedback:

```text
La pieza incumple restricciones de comunicación masiva y presenta problemas de tono respecto al brief
```

Esto demuestra que el reviewer no aprueba automáticamente todo el contenido generado

---

# Costo estimado

Modelo utilizado:

```text
gpt-4.1-mini
```

Costo estimado:

```text
~0.03 USD por brief
```

Costo total aproximado:

```text
< 0.10 USD
```

para los tres briefs

---

# Limitaciones conocidas

* El reviewer es principalmente LLM-based
* No existe fine-tuning
* No existe integración real con plataformas publicitarias
* Las métricas de evaluación son aproximadas para el alcance del reto

---

# Video

Video de sustentación:

https://www.loom.com/share/f8e24b2837e9496b9828d6bf5b3d3ced

---

# Entregables

## Parte A

```text
docs/parte-a.md
```

## Parte B

```text
pipeline.py
outputs/
```

## AI Audit Log

```text
docs/AI_AUDIT_LOG.md
```

## AI Stack

```text
docs/AI_STACK.md
```

## Prompts Versionados

```text
prompts/
```

---

# Reflexión

La principal decisión de diseño fue reducir complejidad

Inicialmente se consideró una arquitectura multiagente con múltiples módulos independientes. Después de revisar la rúbrica se optó por una solución más simple basada en un único pipeline

El objetivo fue maximizar la calidad de los entregables y la capacidad de defender cada decisión durante la sustentación en lugar de construir una solución excesivamente sofisticada para el alcance del reto

Precision: 0.833
Recall: 1.0

# Limitaciones:

- Reviewer presenta 2 falsos positivos sobre 20 piezas.
- Principal causa: clasificación semántica mediante LLM.
- Futuro trabajo: agregar reglas determinísticas adicionales antes de la capa LLM.