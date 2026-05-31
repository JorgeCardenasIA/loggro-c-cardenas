# AI Audit Log - VE-1770 Track C

## Contexto

Escenario elegido: **Track C - Generador de Piezas de Marketing**

Objetivo personal: construir la solución más simple posible que cumpliera los entregables obligatorios y fuera fácil de defender durante la sustentación


# Entrada 1

**Herramienta:** n8n + HTML Parser

**Tarea:**
Procesar el HTML completo del microsite del reto para extraer la información relevante

**Output útil:**
Sí (90%)

**Qué tuve que corregir:**
El HTML contenía mucho contenido visual, navegación y elementos repetidos que generaban ruido para el análisis posterior

**Aprendizaje:**
Antes de pedir ayuda a un LLM es útil convertir documentación extensa en texto estructurado


# Entrada 2

**Herramienta:** ChatGPT GPT-5

**Tarea:**
Generar un prompt inicial para analizar el reto completo

**Output útil:**
Sí (85%)

**Qué tuve que corregir:**
La primera propuesta estaba orientada a construir una solución muy completa y no a maximizar la evaluación del reto

**Aprendizaje:**
Entender la rúbrica suele ser más importante que empezar a programar inmediatamente


# Entrada 3

**Herramienta:** Claude Code

**Tarea:**
Analizar el repositorio completo y proponer una arquitectura para el Track C

**Output útil:**
Parcial (70%)

**Qué tuve que corregir:**
La arquitectura inicial incluía múltiples agentes, carpetas y archivos que aumentaban la complejidad sin aportar valor claro para la evaluación

**Aprendizaje:**
Una arquitectura técnicamente correcta puede ser excesiva para un ejercicio limitado en tiempo


# Entrada 4

**Herramienta:** Claude Code

**Tarea:**
Diseñar una solución multiagente para generación de piezas

**Output útil:**
Parcial (60%)

**Qué tuve que corregir:**
La propuesta incluía Copywriter, Reviewer, FormatPublisher e ImagePromptWriter separados en varios módulos

**Aprendizaje:**
La modularidad tiene costo, no siempre aporta beneficios proporcionales


# Entrada 5

**Herramienta:** ChatGPT GPT-5

**Tarea:**
Revisar la arquitectura propuesta y reducir alcance

**Output útil:**
Sí (95%)

**Qué tuve que corregir:**
Se eliminaron agentes, módulos y archivos que no eran necesarios para cumplir los entregables

**Aprendizaje:**
Reducir alcance correctamente suele generar más valor que agregar funcionalidades


# Entrada 6

**Herramienta:** Claude Code

**Tarea:**
Simplificar la solución hasta una arquitectura mínima viable

**Output útil:**
Sí (90%)

**Qué tuve que corregir:**
Inicialmente seguía proponiendo varios archivos Python y procesos de evaluación complejos

**Aprendizaje:**
Una solución terminada normalmente vale más que una solución ambiciosa incompleta


# Entrada 7

**Herramienta:** Claude Code

**Tarea:**
Implementar el pipeline utilizando LiteLLM

**Output útil:**
No

**Qué tuve que corregir:**
Aparecieron errores de dependencias, imports rotos y conflictos internos de la librería

**Aprendizaje:**
Cada dependencia adicional introduce puntos de fallo que deben justificarse


# Entrada 8

**Herramienta:** ChatGPT GPT-5

**Tarea:**
Analizar los errores de LiteLLM y proponer una alternativa

**Output útil:**
Sí (95%)

**Qué tuve que corregir:**
Se descartó LiteLLM y se migró la implementación al SDK oficial de OpenAI

**Aprendizaje:**
La herramienta más flexible no siempre es la mejor para un problema pequeño


# Entrada 9

**Herramienta:** Claude Code

**Tarea:**
Reescribir el pipeline utilizando OpenAI SDK

**Output útil:**
Sí (95%)

**Qué tuve que corregir:**
Fue necesario ajustar variables de entorno, dependencias y configuración del cliente

**Aprendizaje:**
Reducir dependencias simplifica el mantenimiento y la depuración


# Entrada 10

**Herramienta:** VSCode + Python

**Tarea:**
Ejecutar el pipeline por primera vez

**Output útil:**
Parcial (80%)

**Qué tuve que corregir:**
El pipeline falló inicialmente por configuración incorrecta de credenciales y rutas

**Aprendizaje:**
Antes de revisar el código es importante validar configuración y entorno.


# Entrada 11

**Herramienta:** Claude Code

**Tarea:**
Crear prompts versionados para Copywriter y Reviewer

**Output útil:**
Sí (90%)

**Qué tuve que corregir:**
Las primeras versiones eran demasiado extensas y difíciles de mantener

**Aprendizaje:**
Los prompts deben ser tan simples como el problema que intentan resolver


# Entrada 12

**Herramienta:** OpenAI SDK + Reviewer

**Tarea:**
Generar las piezas para los tres briefs y validar el resultado

**Output útil:**
Sí (95%)

**Qué tuve que corregir:**
Algunas piezas fueron rechazadas por el reviewer debido a restricciones de compliance y tono

**Aprendizaje:**
Un reviewer útil debe ser capaz de rechazar contenido incorrecto y explicar claramente el motivo


# Reflexión Final

La principal lección de este reto fue que la IA acelera significativamente el trabajo, pero no reemplaza el criterio de ingeniería

Durante el ejercicio utilicé IA para comprender el problema, analizar el repositorio, diseñar la arquitectura, generar código y documentar decisiones, sin embargo, varios resultados iniciales eran más complejos de lo necesario para el objetivo real del reto

La decisión más importante fue reducir deliberadamente el alcance, en lugar de construir una arquitectura extensa con múltiples componentes, prioricé una solución mínima viable enfocada en cumplir los entregables obligatorios y facilitar la sustentación

También aprendí que una parte importante de la ingeniería consiste en decidir qué no construir, se descartaron integraciones reales con HubSpot, frontend, bases de datos, Docker y otros componentes que aumentaban la complejidad sin aportar valor significativo para la evaluación

Finalmente, confirmé la importancia de validar el contenido generado por IA, el reviewer resultó tan importante como el generador de contenido, ya que permitió identificar piezas que incumplían restricciones de tono, compliance o brand voice

La lección principal fue que la mejor solución no siempre es la más grande o sofisticada, en este reto, el mayor valor vino de simplificar, priorizar y documentar correctamente las decisiones tomadas
