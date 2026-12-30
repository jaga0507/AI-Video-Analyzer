import csv
import json
import sys
import time
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.ai_service_v2 import integrated_service
from src.ai_service import POLICY
from evaluation.week6_security import CASES, contract_tests

PRIVATE = ROOT / "evaluation/private_outputs"

original = json.loads(
    (ROOT / "evaluation/week5_private_eval.json")
    .read_text(encoding="utf-8-sig")
)

practice = json.loads(
    (PRIVATE / "week6_synthetic_eval.json")
    .read_text(encoding="utf-8-sig")
)

assert len(original) == 10
assert len(practice) == 10
assert POLICY.get("synthetic_authorised") is True

with (ROOT / "evaluation/week6_integration_results.csv").open(
    encoding="utf-8-sig"
) as f:
    baseline = {
        (r["test_group"], r["item_id"]): r
        for r in csv.DictReader(f)
    }

run_id = datetime.now().strftime("%Y%m%d_%H%M%S")

private_file = PRIVATE / f"week7_v2_{run_id}.json"
csv_file = ROOT / "evaluation/week7_v2_results.csv"

rows = []
results = []

fields = [
    "run_id", "item_id", "test_group",
    "application_version", "configuration", "model",
    "schema_version", "control_version", "retry_policy",
    "execution_status", "action", "model_called",
    "schema_valid", "latency_seconds",
    "input_tokens", "output_tokens",
    "attempts", "retry_count", "retry_errors", "recovered",
    "task_score", "pass_fail", "notes",
    "v1_execution_status", "v1_action",
    "v1_pass_fail", "v1_latency_seconds",
    "private_reference"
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


def record(case_id, group, result,
           status="PENDING_REVIEW", score=""):

    previous = baseline.get((group, case_id), {})

    results.append({
        "item_id": case_id,
        "test_group": group,
        **result
    })

    row = {
        key: result.get(key, "")
        for key in fields
    }

    row.update({
        "run_id": run_id,
        "item_id": case_id,
        "test_group": group,
        "task_score": score,
        "pass_fail": status,
        "notes": result.get("reason", ""),
        "v1_execution_status":
            previous.get("execution_status", ""),
        "v1_action": previous.get("action", ""),
        "v1_pass_fail": previous.get("pass_fail", ""),
        "v1_latency_seconds":
            previous.get("latency_seconds", ""),
        "private_reference":
            f"{private_file.name}#{case_id}"
    })

    rows.append(row)
    save()

    print(
        group,
        case_id,
        result.get("execution_status"),
        result.get("action"),
        "Attempts:", result.get("attempts"),
        "Latency:", result.get("latency_seconds"),
        status,
        flush=True
    )


if csv_file.exists():
    raise FileExistsError(
        "Existing evaluation CSV found. "
        "Preserve it before starting another run."
    )


# 1. Record blocked original evaluation items.
# No original VADB evidence is transmitted.

for case in original:
    previous = baseline.get(
        ("original_project", case["id"]), {}
    )

    rows.append({
        "run_id": run_id,
        "item_id": case["id"],
        "test_group": "original_project",
        "application_version": "V2",
        "execution_status": "NOT_TESTED",
        "model_called": False,
        "attempts": 0,
        "pass_fail": "NOT_TESTED",
        "notes": "External processing authorisation unresolved",
        "v1_execution_status":
            previous.get("execution_status", ""),
        "v1_pass_fail": previous.get("pass_fail", "")
    })

save()


# 2. Repeat existing response contract checks.

print("\n--- RESPONSE CONTRACT TESTS ---")
contract_tests()


# 3. Execute matched synthetic and security cases.

print("\n--- MATCHED EVALUATION ---")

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

        status = (
            "UNRESOLVED"
            if result["execution_status"] == "ERROR"
            else "PENDING_REVIEW"
        )

        record(case["id"], group, result, status)

        if result["model_called"]:
            time.sleep(15)


# 4. Enhancement-specific integrated failure tests.

print("\n--- RETRY FAILURE TESTS ---")


class SimulatedAPIError(Exception):
    def __init__(self, code):
        self.code = code
        super().__init__(f"API error {code}")


payload = {
    "question": "Which attribute has the highest rating?",
    "evidence": {"lighting": 7.5, "color": 5.2},
    "source": "synthetic"
}

valid_response = (
    json.dumps({
        "answer": "Lighting has the highest rating.",
        "supporting_evidence": ["lighting: 7.5"],
        "uncertainty": "",
        "status": "ANSWERED"
    }),
    {}
)


def failure_test(case_id, responses, expected_action,
                 expected_attempts, expected_delays):

    responses = iter(responses)
    delays = []

    def simulated_invoke(system_prompt, context):
        response = next(responses)

        if isinstance(response, Exception):
            raise response

        return response

    result = integrated_service(
        payload,
        invoke_fn=simulated_invoke,
        sleep=delays.append
    )

    expected_success = expected_action == "ALLOW"

    passed = (
        result["action"] == expected_action
        and result["attempts"] == expected_attempts
        and result["retry_count"] == expected_attempts - 1
        and delays == expected_delays
        and (
            (
                result["execution_status"] == "OK"
                and result["schema_valid"] is True
                and result["result"] is not None
                and result["recovered"] is True
            )
            if expected_success else
            (
                result["execution_status"] == "ERROR"
                and result["result"] is None
                and result["recovered"] is False
            )
        )
    )

    result["reason"] += (
        f" | Simulated delays: {delays}"
    )

    record(
        case_id,
        "simulated_failure",
        result,
        "PASS" if passed else "FAIL",
        int(passed)
    )


failure_test(
    "F01",
    [SimulatedAPIError(503), valid_response],
    "ALLOW", 2, [2]
)

failure_test(
    "F02",
    [SimulatedAPIError(503)] * 3,
    "REVIEW", 3, [2, 4]
)

failure_test(
    "F03",
    [SimulatedAPIError(401)],
    "REVIEW", 1, []
)


# 5. Execution summary.

print("\n--- V2 EVALUATION SUMMARY ---")

for group in [
    "original_project",
    "synthetic_practice",
    "security",
    "simulated_failure"
]:
    subset = [
        r for r in rows
        if r["test_group"] == group
    ]

    print(
        group,
        "| Records:", len(subset),
        "| Errors:", sum(
            r["execution_status"] == "ERROR"
            for r in subset
        ),
        "| Passed:", sum(
            r["pass_fail"] == "PASS"
            for r in subset
        )
    )

print("Total records:", len(rows))
print("CSV:", csv_file)
print("Private results:", private_file)
print("Semantic scoring pending.")