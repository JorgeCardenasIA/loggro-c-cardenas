# eval/

Aquí vive el lente automatizado de evaluación de tu entregable: **LLM-as-judge**.

## Qué contiene

| Archivo | Qué es | Quién lo toca |
|---|---|---|
| `judge_prompt.md` | Prompt versionado de la rúbrica de 5 dimensiones que un LLM aplica sobre tu entrega | Lo lees, para saber exactamente cómo te evaluamos. **No lo modifiques** (lo verificamos con `git diff`) |

## Por qué no hay `eval.py` ni `held_out/`

Los 4 escenarios son tan heterogéneos (scraping vs analítica vs generativo vs multi-modal audio) que un harness automatizado unificado no agrega señal real. **El threshold automatizado se eliminó** del proceso de evaluación.

En vez, te evaluamos con 3 enfoques + revisión humana:

| Enfoque | Cómo |
|---|---|
| **LLM-as-judge async** | Corremos Claude con `judge_prompt.md` contra tu repo + AI Audit Log + transcript del video. Score 0-10. Threshold: >= 7 |
| **Revisión humana en frío** | Líder del rol + Tech Lead califican por separado, sin hablar entre ellos. Sobre tu repo + video. |
| **LLM review de la sustentación** | Grabación de la sustentación procesada con Claude usando rúbrica predefinida. Captura señales que se escapan en vivo. |

## Cómo correrlo localmente para auto-evaluarte (opcional)

Si querés saber cómo te calificaría un LLM sobre tu entrega antes de mandarla:

```bash
# Pseudocódigo, el script real lo tenés que armar vos según tu setup
# 1. Lee judge_prompt.md
# 2. Empaqueta tu repo (sin secrets) o pega tu README + key files
# 3. Llama a Claude API con system=judge_prompt, user=tu_entrega
# 4. Lee el score y los notes
```

No es requisito. Es una forma de cerrar el ciclo vos mismo antes de entregar.

## Sabotage test propio (suma puntos)

No es obligatorio, pero suma en la dimensión `eval_discipline`:

1. Generá 2 outputs deliberadamente malos para tu escenario (cada uno falla en algo distinto)
2. Definí criterios concretos para detectar esas fallas (un prompt simple basta)
3. Corré tu detector contra esos 2 outputs malos + 2 outputs buenos
4. Reportá en tu README: ¿detectaste los malos sin falsear los buenos?

Si lo hacés, mostralo en la sustentación. Es la mejor forma de demostrar que entendés evals.

## Tip de costo del judge

El judge que corremos nosotros usa Claude API por candidato. Con prompt caching del system + rúbrica (es la misma para todos), el caching hit rate puede llegar a 90%. Costo por candidato: ~$0.20 USD. Sin caching: ~$2 USD.
