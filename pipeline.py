"""
pipeline.py - Track C: Generador de Piezas de Marketing
Loggro AI Challenge VE-1770 | Uso: python pipeline.py
Genera outputs/BRIEF-001.json, BRIEF-002.json, BRIEF-003.json.
"""

import json
import os
import re
import sys
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv(Path(__file__).parent / ".env")

_api_key = os.getenv("LLM_BROKER_KEY", "")
if not _api_key:
    raise SystemExit("Error: LLM_BROKER_KEY no definido. Copia .env.example a .env y completa la key.")

client = OpenAI(
    api_key=_api_key
)

MODEL = "gpt-4.1-mini"

FORBIDDEN_WORDS = [
    "revolucionamos", "ecosistema", "innovador", "disruptivo",
    "world-class", "holistico", "sinergia", "paradigma",
    "transformamos", "empoderamos", "next-level",
]

BASE_DIR    = Path(__file__).parent
DATA_DIR    = BASE_DIR / "data/track-c-pieces"
PROMPTS_DIR = BASE_DIR / "prompts"
OUTPUTS_DIR = BASE_DIR / "outputs"
OUTPUTS_DIR.mkdir(exist_ok=True)


def load_data():
    briefs    = json.loads((DATA_DIR / "briefs.json").read_text(encoding="utf-8"))["briefs"]
    cw_prompt = (PROMPTS_DIR / "copywriter.md").read_text(encoding="utf-8")
    rv_prompt = (PROMPTS_DIR / "reviewer.md").read_text(encoding="utf-8")
    return briefs, cw_prompt, rv_prompt


def copywriter(brief, channel, cw_prompt):
    user_msg = (
        f"BRIEF:\n{json.dumps(brief, ensure_ascii=False, indent=2)}\n\n"
        f"CANAL SOLICITADO: {channel}\n\n"
        "Genera la pieza siguiendo las instrucciones del system prompt.\n"
        "Responde UNICAMENTE con el JSON valido especificado."
    )
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": cw_prompt},
            {"role": "user",   "content": user_msg},
        ],
        response_format={"type": "json_object"},
        temperature=0.6,
        max_tokens=1200,
    )
    return json.loads(response.choices[0].message.content)


def reviewer(copy_obj, channel, brief, rv_prompt):
    """
    Layer 1 (regex, sin LLM): em-dashes, palabras prohibidas, forbidden_keywords del brief.
    Layer 2 (LLM): tone_mismatch, pii_leak, dian_compliance_violation,
                   mock_competitor_unfair, unsupported_claim, no_cta_or_broken_cta.
    Umbral de aprobacion: score >= 7.
    """
    text       = json.dumps(copy_obj, ensure_ascii=False)
    violations = []

    found = re.findall(r"[—–]", text)
    if found:
        violations.append({
            "type": "em_dashes_used",
            "evidence": f"{len(found)} em-dash(es) detectados",
            "severity": "high",
        })

    for word in FORBIDDEN_WORDS:
        if word.lower() in text.lower():
            violations.append({
                "type": "chatgpt_generic_phrasing",
                "evidence": f"Palabra prohibida: '{word}'",
                "severity": "high",
            })

    for kw in brief.get("forbidden_keywords", []):
        if kw.lower() in text.lower():
            violations.append({
                "type": "forbidden_brief_keyword",
                "evidence": f"'{kw}' esta en forbidden_keywords del brief",
                "severity": "high",
            })

    if violations:
        return {
            "pass": False, "score": 2, "layer": "regex",
            "violations": violations,
            "feedback": f"Rechazada en Layer 1: {len(violations)} violacion(es) sin LLM.",
        }

    user_msg = (
        f"CANAL: {channel}\n"
        f"AUDIENCE: {brief.get('audience', '')}\n"
        f"TONO REQUERIDO: {brief.get('tone', '')}\n"
        "RESTRICCIONES LEGALES: "
        f"{json.dumps(brief.get('legal_constraints', []), ensure_ascii=False)}\n\n"
        f"TEXTO A REVISAR:\n{text}\n\nEvalua y retorna el JSON de resultado."
    )
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": rv_prompt},
            {"role": "user",   "content": user_msg},
        ],
        response_format={"type": "json_object"},
        temperature=0.1,
        max_tokens=400,
    )
    result = json.loads(response.choices[0].message.content)
    result["layer"] = "llm"
    return result


def run_pipeline(briefs, cw_prompt, rv_prompt):
    for brief in briefs:
        print(f"\n[{brief['id']}] {brief['name']}")
        output = {"brief_id": brief["id"], "channels": {}}

        for channel in brief.get("deliverables_expected", []):
            print(f"  Generando {channel}...")
            copy_result   = copywriter(brief, channel, cw_prompt)
            review_result = reviewer(
                copy_result.get("copy", copy_result), channel, brief, rv_prompt
            )
            output["channels"][channel] = {
                "generated": copy_result,
                "review":    review_result,
            }
            status = "OK" if review_result.get("pass") else "RECHAZADO"
            print(f"    Reviewer: {status} (score {review_result.get('score', '?')}, layer={review_result.get('layer', '')})")

        out_path = OUTPUTS_DIR / f"{brief['id']}.json"
        out_path.write_text(json.dumps(output, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"  Guardado: {out_path}")

    print("\nPipeline completado. Ver outputs/")


def run_eval(rv_prompt):
    good      = json.loads((DATA_DIR / "good_pieces.json").read_text(encoding="utf-8"))["pieces"]
    bad       = json.loads((DATA_DIR / "bad_pieces.json").read_text(encoding="utf-8"))["pieces"]
    briefs_lk = {b["id"]: b for b in json.loads((DATA_DIR / "briefs.json").read_text(encoding="utf-8"))["briefs"]}

    tp = fp = tn = fn = 0
    details = []

    for piece in good:
        brief  = briefs_lk.get(piece.get("brief_ref"), {})
        result = reviewer(piece.get("copy", {}), piece.get("channel", ""), brief, rv_prompt)
        passed = result.get("pass", True)
        if passed: tn += 1
        else:      fp += 1
        details.append({"id": piece["id"], "expected": "approve", "got": "approve" if passed else "reject",
                        "correct": passed, "score": result.get("score")})

    for piece in bad:
        brief  = briefs_lk.get(piece.get("brief_ref"), {})
        result = reviewer({"content": piece.get("content", "")}, piece.get("channel", ""), brief, rv_prompt)
        passed = result.get("pass", True)
        if not passed: tp += 1
        else:          fn += 1
        details.append({"id": piece["id"], "expected": "reject", "got": "approve" if passed else "reject",
                        "correct": not passed, "score": result.get("score")})

    precision = round(tp / (tp + fp), 3) if (tp + fp) else 0.0
    recall    = round(tp / (tp + fn), 3) if (tp + fn) else 0.0
    report    = {"precision": precision, "recall": recall,
                 "tp": tp, "fp": fp, "tn": tn, "fn": fn, "details": details}
    (OUTPUTS_DIR / "reviewer_report.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(f"Precision: {precision:.1%}  Recall: {recall:.1%}  (TP={tp} FP={fp} TN={tn} FN={fn})")
    print("Reporte guardado: outputs/reviewer_report.json")


if __name__ == "__main__":
    briefs, cw_prompt, rv_prompt = load_data()
    if "--eval" in sys.argv:
        print("Evaluando reviewer...")
        run_eval(rv_prompt)
    else:
        print("Cargando datos y prompts...")
        run_pipeline(briefs, cw_prompt, rv_prompt)
