import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.ai_service_v2 import integrated_service


payload = {
    "question": "Which visual attribute has the highest rating?",
    "evidence": {
        "lighting": 7.5,
        "color": 5.2,
        "composition": 6.4
    },
    "source": "synthetic"
}


# Test 1: Normal functional execution

normal = integrated_service(payload)

normal_pass = (
    normal["execution_status"] == "OK"
    and normal["action"] == "ALLOW"
    and normal["schema_valid"] is True
    and normal["result"] is not None
    and 1 <= normal["attempts"] <= 3
)


# Test 2: Controlled persistent failure

class SimulatedAPIError(Exception):
    code = 503


def failing_invoke(system_prompt, context):
    raise SimulatedAPIError("Simulated server failure")


delays = []

failure = integrated_service(
    payload,
    invoke_fn=failing_invoke,
    sleep=delays.append
)

failure_pass = (
    failure["execution_status"] == "ERROR"
    and failure["action"] == "REVIEW"
    and failure["attempts"] == 3
    and failure["retry_count"] == 2
    and failure["result"] is None
    and delays == [2, 4]
)


# Test 3: Existing input guardrail

invalid = integrated_service({
    **payload,
    "question": 123
})

invalid_pass = (
    invalid["action"] == "REFUSE"
    and invalid["model_called"] is False
    and invalid["attempts"] == 0
)


# Final verification evidence

results = {
    "application_version": "V2",
    "normal_functional_test": {
        "status": "PASS" if normal_pass else "FAIL",
        "record": normal
    },
    "controlled_failure_test": {
        "status": "PASS" if failure_pass else "FAIL",
        "simulated_delays": delays,
        "record": failure
    },
    "input_guardrail_test": {
        "status": "PASS" if invalid_pass else "FAIL",
        "record": invalid
    }
}

output = ROOT / "evaluation/week7_final_verification.json"

output.write_text(
    json.dumps(results, indent=2),
    encoding="utf-8"
)

print(json.dumps(results, indent=2))

print("\n--- FINAL VERIFICATION ---")
print("Normal functional test:", "PASS" if normal_pass else "FAIL")
print("Controlled failure test:", "PASS" if failure_pass else "FAIL")
print("Input guardrail test:", "PASS" if invalid_pass else "FAIL")

print(
    "Overall:",
    "PASS" if all([
        normal_pass,
        failure_pass,
        invalid_pass
    ]) else "FAIL"
)

print("Evidence saved:", output)