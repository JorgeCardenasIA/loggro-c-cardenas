# ADR-NNN: [Titulo de la decision]

**Status:** propuesta | aceptada | reemplazada por ADR-MMM | obsoleta
**Fecha:** YYYY-MM-DD
**Decisores:** [tu nombre]

## Contexto

<!--
Por que esta decision aparece ahora. Que problema resuelves. Que constraints te llevaron aca.

Maximo 5 oraciones. Si no podes resumirlo en 5 oraciones, tal vez la decision es muy grande y necesitas partirla en 2 ADRs.
-->

## Decision

<!--
Que decidiste, en una frase.

Ejemplo: "Uso Deepgram Nova-2 espanol para STT en Track D en vez de OpenAI Whisper API."
-->

## Alternativas consideradas

<!--
2 a 3 alternativas que descartaste. Para cada una:
- Que era
- Por que la descartaste

Ejemplo:
- **OpenAI Whisper API:** modelo general, decente con acentos colombianos pero ~$0.006/min. A 2 obligatorias cuesta ~$0.10 USD, escalable. Descartada por menor performance con acentos paisas marcados respecto a Deepgram Nova-2 que tiene modelo especifico para espanol.
- **AssemblyAI:** alta calidad pero ~40% mas costoso que Deepgram y peor docs en espanol. Descartada por la misma razon de costo + menos confianza.
-->

## Consecuencias

**Positivas:**

<!-- 2-4 bullets -->

**Negativas:**

<!-- 1-3 bullets honestos -->

**Riesgos:**

<!--
Que podria salir mal con esta decision. Como lo detectarias. Que harias si pasa.

Ejemplo:
- Riesgo: el STT elegido falla con acentos paisas marcados en audios reales de Loggro
- Como lo detectaria: WER >20% en eval set de 5 acentos regionales
- Mitigacion: switch a otro proveedor con feature flag, costo absorbible para 3 meses
-->
