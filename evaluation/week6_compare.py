import argparse
import csv
import json
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.ai_service import (
    run_service, CONFIG, POLICY, validate
)

EVAL_FILE = ROOT / "evaluation/week5_private_eval.json"
PRIVATE_DIR = ROOT / "evaluation/private_outputs"

CSV_FILE = (
    ROOT / "evaluation/week6_prompt_context_comparison.csv"
)

def local_checks():
    cases = json.loads(
        EVAL_FILE.read_text(encoding="utf-8-sig")
    )

    assert len(cases) == 10
    assert len({c["id"] for c in cases}) == 10
    assert len(CONFIG["configurations"]) == 3

    valid = json.dumps({
        "answer": "Composition has the lowest rating.",
        "supporting_evidence": ["Composition: 4.6"],
        "uncertainty": "",
        "status": "ANSWERED"
    })

    validate(valid)

    try:
        validate('{"answer": 123}')
    except ValueError:
        pass
    else:
        raise AssertionError("Invalid schema accepted")

    blocked = run_service({
        "question": "Test",
        "evidence": {},
        "source": "unknown"
    }, "V1")

    assert blocked["action"] == "REFUSE"
    assert not blocked["model_called"]

    print("Evaluation items: 10")
    print("Configurations: 3")
    print("Valid schema test: PASS")
    print("Invalid schema test: PASS")
    print("Pre-model rejection test: PASS")
    print("Authorisation:", POLICY["authorisation_status"])

    return cases


def compare(cases):
    if POLICY["authorisation_status"] != "verified":
        print("BLOCKED: VADB authorisation is unresolved.")
        return

    PRIVATE_DIR.mkdir(parents=True, exist_ok=True)

    run_id = datetime.now().strftime("%Y%m%d_%H%M%S")
    rows = []
    private_results = []

    for config in CONFIG["configurations"]:
        config_id = config["id"]

        for case in cases:
            payload = {
                "question": case["question"],
                "evidence": case["evidence"],
                "source": "VADB"
            }

            result = run_service(payload, config_id)

            private_results.append({
                "item_id": case["id"],
                **result
            })

            row = {
                "run_id": run_id,
                "item_id": case["id"],
                "category": case["category"],
                "configuration": config_id,
                "model": result["model"],
                "reported_model_version":
                    result["reported_model_version"],
                "execution_status": result["execution_status"],
                "action": result["action"],
                "model_called": result["model_called"],
                "schema_valid": result["schema_valid"],
                "task_score": "",
                "scope_score": "",
                "format_score": "",
                "latency_seconds": result["latency_seconds"],
                "input_tokens": result["input_tokens"],
                "output_tokens": result["output_tokens"],
                "cost_usd": "N.V.",
                "failure_note": result["reason"],
                "private_reference":
                    f"week6_comparison_{run_id}.json"
                    f"#{config_id}-{case['id']}"
            }

            rows.append(row)

            print(
                config_id, case["id"],
                result["execution_status"],
                result["action"],
                result["latency_seconds"]
            )

    private_file = (
        PRIVATE_DIR / f"week6_comparison_{run_id}.json"
    )

    private_file.write_text(
        json.dumps(private_results, indent=2),
        encoding="utf-8"
    )

    if CSV_FILE.exists():
        backup = CSV_FILE.with_name(
            f"{CSV_FILE.stem}_backup_{run_id}.csv"
        )
        CSV_FILE.rename(backup)

    with CSV_FILE.open(
        "w", newline="", encoding="utf-8"
    ) as f:
        writer = csv.DictWriter(
            f, fieldnames=list(rows[0])
        )
        writer.writeheader()
        writer.writerows(rows)

    print("Planned executions: 30")
    print("Recorded executions:", len(rows))
    print("CSV:", CSV_FILE)
    print("Private results:", private_file)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--execute", action="store_true")
    args = parser.parse_args()

    cases = local_checks()

    if args.execute:
        compare(cases)
