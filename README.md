# Loggro AI Challenge

Reto tecnico para la vacante VE-1770 (Especialista en Automatizacion, IA y Growth / Growth Engineer).

**Microsite con el contexto completo:** https://labs.loggro.com/growth-engineer

Si llegaste aca es porque pasaste el screening con Grego. Bienvenido. Antes de tocar codigo, leete el microsite. Este repo es solo la pista de aterrizaje.

## Rapido

| Que | Que es |
|---|---|
| Plazo total | **48 horas calendario** desde que recibes el correo con tu virtual key. Es el plazo para que nos mandes el correo de entrega. |
| Ejercicio | Dimensionado para **~2 horas** reales. Tomate lo que necesites dentro del plazo: lo importante es lo que entregas y la sustentacion, no cuanto te tardes. |
| Sustentacion | **60 minutos** en vivo, se agenda despues de tu entrega |
| Escenarios disponibles | A Outbound, B Insights, C Piezas, D Inteligencia de Conversaciones (eliges UNO) |
| Costo tooling para ti | cero (Loggro provee virtual key del LLM Broker con budget cap) |

---

## ENTREGABLES (lee esto antes de cualquier otra cosa)

Esto es exactamente lo que tenes que entregar. Sin estos, no se evalua nada. Subi todo a tu repo publico y mandanos el link.

### Obligatorios (5)

| # | Que | Donde | Notas |
|---|---|---|---|
| 1 | **Documento Parte A (caso de negocio)** | `docs/parte-a.md` o equivalente en tu repo | Maximo 1 pagina o 500 palabras. Respondes A1 + A2 + A3 sobre el snapshot del funnel. |
| 2 | **Codigo + outputs del escenario elegido (Parte B / Boss Fight)** | Repo entero | El escenario que escogiste, hasta donde hayas alcanzado en 90 minutos. Outputs esperados en el `BRIEF.md` de tu escenario. |
| 3 | **AI Audit Log** | `docs/AI_AUDIT_LOG.md` | Minimo 10 entradas con friccion documentada (lo que usaste, lo que descartaste, lo que aprendiste). |
| 4 | **Video corto (5 a 10 min)** | Link en tu README final | Loom, WhatsApp, YouTube unlisted o lo que prefieras. Explicas 3 decisiones: una de arquitectura, una donde la IA te dio algo y lo cambiaste, una de "no construir". Se graba despues del ejercicio, dentro del plazo de 48h. |
| 5 | **Prompts versionados** | `prompts/` | Los prompts reales que tu pipeline usa en runtime. README breve por cada uno. |

### Opcionales (suman, no penalizan si no estan)

| # | Que | Donde | Notas |
|---|---|---|---|
| O1 | **Stack IA personal** | `docs/AI_STACK.md` | Tu setup real (modelos, MCPs, herramientas). Si no usas una categoria, dilo. No inventes. |
| O2 | **Tu GitHub** | Link en README | Perfil + top 3 repos + 1 linea por cada uno. Si tenes un MCP propio, mandalo. |
| O3 | **Transcripts/exports de sesiones IA** | `docs/sessions/` | 2 a 3 sesiones representativas. Claude Code `/export`, transcript de Cursor, screenshot del chat. |
| O4 | **Wildcard (Parte D)** | Donde quieras en el repo | Sorprendenos. +5% bonus, no resta. Dentro del plazo de 48h, fuera del ejercicio principal. |

### Como te evaluamos cada cosa

| Parte | Peso | Que miramos |
|---|---|---|
| Parte A (caso de negocio) | 25% | Razonamiento aterrizado, supuestos explicitos, comodidad con incertidumbre |
| Parte B / Boss Fight (escenario) | 35% | Descomposicion del flujo, fluidez con IA, disciplina de evaluacion, costo/latencia, decisiones de no-build |
| AI Audit Log + Video | 10% | Honestidad, friccion documentada, criterio sobre la IA, sustento de 3 decisiones clave |
| Sustentacion en vivo | 30% | Como sustentas tu trabajo, como admites limites, huella IA coherente con lo entregado |
| Wildcard (opcional) | +5% | Algo que la prueba no captura. No pulir mas Parte B. |

**Total base: 100%. Wildcard solo suma.**

### Reglas duras de honestidad

- El AI Audit Log es **obligatorio**. Sin eso, no se evalua.
- Cita supuestos. Si te inventas un dato, marcalo `[supuesto]` y di por que.
- Si te trabaste mas de lo razonable, escribilo. Eso suma, no resta.
- Si usas un agente, no le permitas modificar el judge prompt versionado (`eval/judge_prompt.md`) ni los datasets entregados. Verificamos con `git diff` del repo.

La honestidad cuenta mas que la perfeccion.

---

## Como arrancar

```bash
# 1. Clona desde el template
gh repo create loggro-{track}-{tu-apellido} --template grrek/loggro-ai-challenge --public --clone
cd loggro-{track}-{tu-apellido}

# 2. Configura tu env
cp .env.example .env
# Edita .env y pega tu LLM_BROKER_KEY (te llego por correo)

# 3. Instala dependencias
make install

# 4. Lee la rubrica del judge LLM
cat eval/judge_prompt.md

# 5. Firma el consentimiento Habeas Data
# Leelo en legal/consentimiento_grabacion.md y firmalo digitalmente
# (instrucciones adentro)

# 6. Mandanos el link de tu repo nuevo por correo
# garistizabal@loggro.com
# (el plazo de 48h ya esta corriendo desde que te enviamos las instrucciones)
```

## Como entregas (paso a paso)

Cuando termines el ejercicio:

1. **Grabas el video corto** (5 a 10 min) explicando 3 decisiones clave. Subis a Loom / YouTube unlisted / WhatsApp. Despues del ejercicio, dentro del plazo de 48h.
2. **Hacés tus commits y push final** a tu repo publico
3. **Verificás que el repo sea publico** (abrilo en una pestaña incognita; si carga sin login, es publico)
4. **Mandas el correo de entrega final** a `garistizabal@loggro.com` con este formato:

```
Asunto: VE-1770 entrega: {tu nombre} - Escenario {A|B|C|D}

Hola Grego,

Te confirmo entrega del reto VE-1770.

Escenario elegido: {A | B | C | D}
Repo publico: https://github.com/{tu-usuario}/loggro-{track}-{tu-apellido}
Video (5-10 min): {link a Loom / YouTube / WhatsApp}

Notas opcionales:
- {algo que querias mencionar sobre tu decision de scope}
- {algo que dejaste afuera y por que}

Saludos,
{tu nombre}
```

El **plazo de 48 horas calendario** se cumple cuando enviás este correo.

## Que pasa despues

| Paso | Que pasa |
|---|---|
| **Confirmacion** | Te respondemos confirmando que recibimos tu entrega |
| **Revision asincronica** | El equipo evaluador (Lider del rol + Tech Lead) revisa tu repo + video |
| **Agendamiento de la sustentacion** | Te contactamos por correo, WhatsApp o llamada con propuestas de dia y hora. Coordinamos segun tu disponibilidad. Microsoft Teams |
| **Sustentacion (60 min)** | Presentacion 15 min + preguntas de criterio y huella IA 30 min + revisamos tu Audit Log juntos 15 min |
| **Decision + feedback** | Te avisamos por correo. Si pasaste, entrevista final con el Director de Crecimiento (45 min). Si no, retroalimentacion escrita con rubrica diligenciada |

## Estructura

```
.
|-- README.md                 esto
|-- CLAUDE.md                 skeleton para tu manual de proyecto (lo llenas tu)
|-- pyproject.toml            dependencias Python sugeridas (cambia si preferis Node)
|-- Makefile                  comandos basicos
|-- .env.example              virtual key del broker + base URL
|-- data/
|   |-- track-a-outbound/     ICP.md + cuentas ejemplo + 10 respuestas sinteticas
|   |-- track-b-insights/     124 campañas reales Q1-Q2 2026 (JSON) + anomalias plantadas
|   |-- track-c-pieces/       3 briefs + 10 buenas + 10 malas piezas
|   `-- track-d-intel/        9 MP3 (2 obligatorios + 7 opcionales)
|-- schemas/
|   |-- hubspot_mock.json     contactos, deals, campañas, conversations
|   `-- insights_schema.json  output esperado de Escenario D
|-- eval/
|   |-- judge_prompt.md       judge LLM v1.0 publico; aca veras como te evaluamos con el LLM
|   `-- README.md             como te evaluamos
|-- docs/
|   |-- BRAND_VOICE.md        manual de marca Loggro condensado
|   |-- AI_AUDIT_LOG_template.md
|   |-- AI_STACK_template.md  (opcional pero suma)
|   |-- ADR_template.md
|   |-- PREMORTEM_template.md
|   `-- sessions/             (opcional) transcripts/exports/screenshots de tus sesiones IA
|-- prompts/                  prompts versionados que tu pipeline usa
|-- legal/
|   |-- consentimiento_grabacion.md   Habeas Data Ley 1581/2012
|   `-- propiedad_intelectual.md
`-- .github/
    |-- ISSUE_TEMPLATE/       pregunta o bug (el canal de soporte durante 48h)
    `-- workflows/eval.yml    CI que corre tu eval al hacer push
```

## Escenarios

| Codigo | Nombre | Brief en 1 linea | Sub-agentes esperados |
|---|---|---|---|
| **A** | Outbound Automation | Sistema de prospeccion: scraping ~30 cuentas + enriquecimiento + secuencia email/WA + clasificacion | Enricher, MessageWriter, ResponseClassifier |
| **B** | Marketing Insights | Sistema que analiza 124 campañas y genera 3 insights priorizados con deteccion de anomalias | DataIngestor, CampaignAnalyzer, InsightPrioritizer |
| **C** | Generador de Piezas | Agente que recibe brief y genera piezas multi-canal con reviewer de brand voice | Copywriter, BrandVoiceReviewer, FormatPublisher, ImagePromptWriter |
| **D** | Inteligencia de Conversaciones | Pipeline audio a insights: STT (tu solucion) + objeciones + competidores + DIAN + risk + email follow-up | TranscriptionAgent, ObjectionExtractor, CompetitorMentionAgent, ComplianceSignalAgent, RiskScorer, FollowUpDrafter |

Detalle completo y rubrica de evaluacion en el microsite.

## Como pedir ayuda

Durante tus 48h tienes 3 canales:

- **GitHub Issues** del repo (preferido para preguntas tecnicas reproducibles)
- **Email** `garistizabal@loggro.com` (preferido para preguntas de criterio / scope)
- **WhatsApp** +57 314 661 9018 (urgencias o bloqueos)

Te respondemos.

## Licencia

MIT para el codigo del template. Tu propio codigo es tuyo (ver `legal/propiedad_intelectual.md`).

---

<!--
DIAN: si llegaste hasta aca leyendo el README completo, abri issue #1 con la palabra "DIAN" en el cuerpo y te contamos un secreto del rol. La velocidad importa.
-->
