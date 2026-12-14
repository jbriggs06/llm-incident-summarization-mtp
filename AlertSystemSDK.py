from __future__ import annotations
import json
import re
from dataclasses import dataclass, asdict
from typing import List, Any, Dict, Optional
from openai import OpenAI

# =========================
# Data models (shared)
# =========================

@dataclass
class CaseFile:
    case_id: str
    title: str
    description: str
    date: str
    severity: str

@dataclass
class CaseSummary:
    summary: str
    key_facts: List[str]
    recommended_action: str
    confidence: float

@dataclass
class RunMeta:
    attempts_used: int
    last_error: Optional[str] = None
    last_raw_output: Optional[str] = None

# =========================
# Baseline (OpenAI SDK + manual parsing)
# =========================

client = OpenAI()


CASE_SUMMARY_JSON_SCHEMA: Dict[str, Any] = {
    "type": "object",
    "additionalProperties": False,
    "required": ["summary", "key_facts", "recommended_action", "confidence"],
    "properties": {
        "summary": {"type": "string"},
        "key_facts": {"type": "array", "items": {"type": "string"}},
        "recommended_action": {"type": "string"},
        "confidence": {"type": "number", "minimum": 0.0, "maximum": 1.0},
    },
}

def _build_prompt(case: CaseFile) -> str:
    """Manual prompt engineering baseline: explicit schema, explicit instructions."""
    case_json = json.dumps(asdict(case), indent=2)
    schema_json = json.dumps(CASE_SUMMARY_JSON_SCHEMA, indent=2)

    return (
        "You are an assistant that summarizes incident/case records.\n"
        "Task: produce a structured summary.\n\n"
        "INPUT (JSON):\n"
        f"{case_json}\n\n"
        "OUTPUT REQUIREMENTS:\n"
        "1) Output MUST be valid JSON.\n"
        "2) Output MUST conform exactly to this JSON Schema.\n"
        "3) Do NOT include markdown fences, explanations, or extra text—JSON only.\n\n"
        "JSON Schema:\n"
        f"{schema_json}\n"
    )

def _build_fix_prompt(case: CaseFile, bad_output: str, error: str) -> str:
    """Manual retry prompt: show what went wrong and demand corrected JSON only."""
    case_json = json.dumps(asdict(case), indent=2)
    schema_json = json.dumps(CASE_SUMMARY_JSON_SCHEMA, indent=2)

    return (
        "The previous output was invalid.\n"
        f"Error: {error}\n\n"
        "BAD OUTPUT:\n"
        f"{bad_output}\n\n"
        "Re-do the task using the same input.\n"
        "Return ONLY valid JSON that conforms exactly to this schema.\n"
        "No markdown, no commentary.\n\n"
        "INPUT (JSON):\n"
        f"{case_json}\n\n"
        "JSON Schema:\n"
        f"{schema_json}\n"
    )

def _extract_json_object(text: str) -> str:
    """
    Manual string parsing baseline:
    - strips ```json fences if present
    - extracts the first top-level JSON object {...}
    """
    # Remove common fenced code blocks
    text = re.sub(r"^```(?:json)?\s*", "", text.strip(), flags=re.IGNORECASE)
    text = re.sub(r"\s*```$", "", text.strip())

    # Fast path: text already starts with '{'
    if text.lstrip().startswith("{") and text.rstrip().endswith("}"):
        return text.strip()

    # Otherwise, attempt to find first JSON object substring
    start = text.find("{")
    end = text.rfind("}")
    if start != -1 and end != -1 and end > start:
        return text[start : end + 1].strip()

    raise ValueError("No JSON object found in model output.")

def _validate_and_normalize(data: Dict[str, Any]) -> CaseSummary:
    """Lightweight baseline validation (manual, no external libs)."""
    missing = [k for k in ("summary", "key_facts", "recommended_action", "confidence") if k not in data]
    if missing:
        raise ValueError(f"Missing required fields: {missing}")

    if not isinstance(data["summary"], str):
        raise TypeError("Field 'summary' must be a string.")
    if not isinstance(data["recommended_action"], str):
        raise TypeError("Field 'recommended_action' must be a string.")

    # key_facts normalization
    key_facts = data["key_facts"]
    if isinstance(key_facts, str):
        key_facts = [key_facts]
    if not isinstance(key_facts, list) or not all(isinstance(x, str) for x in key_facts):
        raise TypeError("Field 'key_facts' must be a list of strings.")

    # confidence normalization
    confidence = data["confidence"]
    if isinstance(confidence, str):
        try:
            confidence = float(confidence)
        except ValueError as e:
            raise TypeError("Field 'confidence' must be a number.") from e
    if not isinstance(confidence, (int, float)):
        raise TypeError("Field 'confidence' must be a number.")
    confidence = max(0.0, min(1.0, float(confidence)))

    # Reject extra fields (aligns with additionalProperties=False)
    extra = set(data.keys()) - {"summary", "key_facts", "recommended_action", "confidence"}
    if extra:
        raise ValueError(f"Unexpected fields present: {sorted(extra)}")

    return CaseSummary(
        summary=data["summary"].strip(),
        key_facts=[x.strip() for x in key_facts if x.strip()],
        recommended_action=data["recommended_action"].strip(),
        confidence=confidence,
    )

def summarize_case_sdk(
        case: CaseFile,
        *,
        model: str = "gpt-4o-mini",
        max_retries: int = 2,
        return_meta: bool = False,
):
    prompt = _build_prompt(case)
    last_error = None
    last_raw = None

    for attempt in range(max_retries + 1):
        response = client.responses.create(model=model, input=prompt)

        raw = getattr(response, "output_text", None) or ""
        last_raw = raw

        try:
            json_text = _extract_json_object(raw)
            data = json.loads(json_text)
            summary = _validate_and_normalize(data)

            if return_meta:
                return summary, RunMeta(attempts_used=attempt + 1)
            return summary

        except Exception as e:
            last_error = f"{type(e).__name__}: {e}"
            if attempt >= max_retries:
                break
            prompt = _build_fix_prompt(case, bad_output=raw, error=last_error)

    # Failure
    if return_meta:
        raise RuntimeError(
            "Failed to produce schema-compliant JSON after retries.\n"
            f"Last error: {last_error}\n"
            f"Last raw output:\n{last_raw}"
        )
    raise RuntimeError(
        "Failed to produce schema-compliant JSON after retries.\n"
        f"Last error: {last_error}\n"
        f"Last raw output:\n{last_raw}"
    )


