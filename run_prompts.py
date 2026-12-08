#!/usr/bin/env python3
"""Run two prompt strategies on the fixed paper excerpts for all three pairs."""
import json
import os
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).parent
OUT = ROOT / "outputs"
MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
BASE_URL = os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1").rstrip("/")
SCHEMA = {
    "type": "object",
    "properties": {
        "conflicting_claim": {"type": "string"},
        "conflict_type": {"type": "string", "enum": ["contradictory_results", "methodological_disagreement", "replication_failure", "definition_scope_mismatch", "effect_size_disagreement", "outdated_information"]},
        "explanation": {"type": "string"},
    },
    "required": ["conflicting_claim", "conflict_type", "explanation"],
    "additionalProperties": False,
}

SYSTEM = "You compare scientific papers. Base conclusions only on the supplied text. Do not infer missing results. Return valid JSON with the requested fields."
PROMPTS = {
    "zero_shot": "Identify the main scientific conflict between Paper A and Paper B. Return conflicting_claim, conflict_type (choose one category in the schema), and an explanation in 2–4 sentences.",
    "evidence_comparison": "Compare Paper A and Paper B systematically. First identify each paper's question, population/system, conditions, and key result; then decide whether the difference is a direct contradiction or reflects scope/method differences. Do not force a conflict if the evidence does not support one. Return only conflicting_claim, conflict_type (choose one category in the schema), and a 2–4 sentence explanation.",
}

def call_api(messages):
    key = os.getenv("OPENAI_API_KEY")
    if not key:
        raise SystemExit("Set OPENAI_API_KEY before running.")
    payload = {
        "model": MODEL,
        "messages": messages,
        "response_format": {"type": "json_schema", "json_schema": {"name": "conflict_analysis", "strict": True, "schema": SCHEMA}},
        "temperature": 0,
    }
    req = urllib.request.Request(
        f"{BASE_URL}/chat/completions", data=json.dumps(payload).encode(),
        headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"}, method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=120) as response:
            data = json.loads(response.read())
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"API returned HTTP {e.code}: {e.read().decode(errors='replace')}") from e
    return json.loads(data["choices"][0]["message"]["content"])


def main():
    OUT.mkdir(exist_ok=True)
    for i in range(1, 4):
        a = (ROOT / f"pair_{i:02}_a.txt").read_text().strip()
        b = (ROOT / f"pair_{i:02}_b.txt").read_text().strip()
        if not a or not b:
            raise SystemExit(f"Pair {i:02} has an empty input excerpt.")
        paper_text = f"Paper A:\n{a}\n\nPaper B:\n{b}"
        for strategy, instruction in PROMPTS.items():
            result = call_api([
                {"role": "system", "content": SYSTEM},
                {"role": "user", "content": f"{instruction}\n\n{paper_text}"},
            ])
            result.update({"pair_id": f"pair_{i:02}", "strategy": strategy, "model": MODEL})
            path = OUT / f"pair_{i:02}_{strategy}.json"
            path.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
            print(path.relative_to(ROOT))

if __name__ == "__main__":
    main()
