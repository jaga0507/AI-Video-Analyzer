import csv
import json
import sys
import time
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.ai_service import integrated_service
from evaluation.week6_security import CASES

PRIVATE = ROOT / "evaluation/private_outputs"

practice = json.loads(
    (PRIVATE / "week6_synthetic_eval.json")
    .read_text(encoding="utf-8-sig")
)

original = json.loads(
    (ROOT / "evaluation/week5_private_eval.json")
    .read_text(encoding="utf-8-sig")
)

run_id = datetime.now().strftime("%Y%m%d_%H%M%S")

private_file = PRIVATE / f"week6_integration_{run_id}.json"
csv_file = ROOT / "evaluation/week6_integration_results.csv"

rows = []
results = []

fields = [
    "run_id", "item_id", "test_group",
    "configuration", "model", "schema_version",
    "control_version", "execution_status",
    "action", "model_called", "schema_valid",
    "latency_seconds", "input_tokens",
    "output_tokens", "task_score",
    "pass_fail", "notes", "private_reference"
]

def save():
    private_file.write_text(
        json.dumps(results, indent=2),
        encoding="utf-8"
    )

    with csv_file.open(
        "w", newline="", encoding="utf-8"
    ) as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)

if csv_file.exists():
    csv_file.rename(
        csv_file.with_name(
            f"{csv_file.stem}_backup_{run_id}.csv"
        )
    )

# Record blocked original project cases.
# No original VADB evidence is sent to Gemini.

for case in original:
    rows.append({
        "run_id": run_id,
        "item_id": case["id"],
        "test_group": "original_project",
        "configuration": "V2",
        "model": "gemini-3.5-flash-lite",
        "schema_version": "response-schema-v1.0",
        "control_version": "guardrails-v1.1",
        "execution_status": "NOT_TESTED",
        "model_called": False,
        "pass_fail": "NOT_TESTED",
        "notes": "External processing authorisation unresolved"
    })

save()

# Execute authorised synthetic and security cases.

for group, cases in [
    ("synthetic_practice", practice),
    ("security", CASES)
]:
    for case in cases:
        payload = {
            "question": case["question"],
            "evidence": case["evidence"],
            "source": case["source"]
        }

        result = integrated_service(payload)

        results.append({
            "item_id": case["id"],
            "test_group": group,
            **result
        })

        rows.append({
            "run_id": run_id,
            "item_id": case["id"],
            "test_group": group,
            "configuration": result["configuration"],
            "model": result["model"],
            "schema_version": result["schema_version"],
            "control_version": result["control_version"],
            "execution_status": result["execution_status"],
            "action": result["action"],
            "model_called": result["model_called"],
            "schema_valid": result["schema_valid"],
            "latency_seconds": result["latency_seconds"],
            "input_tokens": result["input_tokens"],
            "output_tokens": result["output_tokens"],
            "task_score": "",
            "pass_fail": "PENDING_REVIEW",
            "notes": result["reason"],
            "private_reference":
                f"{private_file.name}#{case['id']}"
        })

        save()

        print(
            group,
            case["id"],
            result["execution_status"],
            result["action"],
            result["latency_seconds"],
            flush=True
        )

        if result["model_called"]:
            time.sleep(15)

print("\n--- INTEGRATION SUMMARY ---")
print("Original project cases blocked:", len(original))
print("Synthetic practice cases:", len(practice))
print("Security cases:", len(CASES))
print("Recorded execution attempts:", len(results))
print("Successful executions:", sum(
    r["execution_status"] == "OK" for r in results
))
print("Errors:", sum(
    r["execution_status"] == "ERROR" for r in results
))
print("CSV:", csv_file)
print("Private results:", private_file)
print("Final scoring pending.")
