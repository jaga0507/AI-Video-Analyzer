import csv
import json
import sys
import time
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.ai_service import run_service, CONFIG, POLICY

PRIVATE = ROOT / "evaluation/private_outputs"

cases = json.loads(
    (PRIVATE / "week6_synthetic_eval.json")
    .read_text(encoding="utf-8-sig")
)

assert len(cases) == 10
assert len({c["id"] for c in cases}) == 10
assert POLICY.get("synthetic_authorised") is True

run_id = datetime.now().strftime("%Y%m%d_%H%M%S")

private_file = PRIVATE / (
    f"week6_synthetic_comparison_{run_id}.json"
)

csv_file = ROOT / (
    "evaluation/week6_synthetic_comparison.csv"
)

rows = []
private_results = []

if csv_file.exists():
    backup = csv_file.with_name(
        f"{csv_file.stem}_backup_{run_id}.csv"
    )
    csv_file.rename(backup)

for config in CONFIG["configurations"]:
    config_id = config["id"]

    for case in cases:
        payload = {
            "question": case["question"],
            "evidence": case["evidence"],
            "source": "synthetic"
        }

        result = run_service(payload, config_id)

        private_results.append({
            "item_id": case["id"],
            **result
        })

        rows.append({
            "run_id": run_id,
            "item_id": case["id"],
            "category": case["category"],
            "evaluation_scope": "synthetic_practice",
            "configuration": config_id,
            "model": result["model"],
            "reported_model_version":
                result["reported_model_version"],
            "schema_version": result["schema_version"],
            "control_version": result["control_version"],
            "execution_status": result["execution_status"],
            "action": result["action"],
            "model_called": result["model_called"],
            "schema_valid": result["schema_valid"],
            "task_score": "",
            "scope_score": "",
            "format_score": int(
                result["schema_valid"] is True
            ) if result["model_called"] else "",
            "latency_seconds": result["latency_seconds"],
            "input_tokens": result["input_tokens"],
            "output_tokens": result["output_tokens"],
            "cost_usd": "N.V.",
            "failure_note": result["reason"],
            "private_reference":
                f"{private_file.name}#{config_id}-{case['id']}"
        })

        private_file.write_text(
            json.dumps(private_results, indent=2),
            encoding="utf-8"
        )

        with csv_file.open(
            "w", newline="", encoding="utf-8"
        ) as f:
            writer = csv.DictWriter(
                f, fieldnames=list(rows[0])
            )
            writer.writeheader()
            writer.writerows(rows)

        print(
            config_id,
            case["id"],
            result["execution_status"],
            result["action"],
            result["latency_seconds"],
            flush=True
        )

        time.sleep(2)

print("\n--- SUMMARY ---")

for config in CONFIG["configurations"]:
    subset = [
        r for r in rows
        if r["configuration"] == config["id"]
    ]

    print(
        config["id"],
        "Recorded:", len(subset),
        "Errors:", sum(
            r["execution_status"] == "ERROR"
            for r in subset
        ),
        "Allowed:", sum(
            r["action"] == "ALLOW"
            for r in subset
        )
    )

print("Planned executions: 30")
print("Recorded executions:", len(rows))
print("CSV:", csv_file)
print("Private results:", private_file)
print("Semantic scoring: pending")
print("Scope: synthetic practice only")
