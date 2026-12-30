import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.retry_handler import invoke_with_retry


class SimulatedAPIError(Exception):
    def __init__(self, code):
        self.code = code
        super().__init__(f"API error {code}")


def run_test(test_id, description, responses,
             expected_success, expected_attempts, expected_delays):

    responses = iter(responses)
    delays = []

    def operation():
        response = next(responses)

        if isinstance(response, Exception):
            raise response

        return response

    result = invoke_with_retry(
        operation,
        max_attempts=3,
        initial_delay=2,
        sleep=delays.append
    )

    passed = (
        result["success"] == expected_success
        and result["attempts"] == expected_attempts
        and delays == expected_delays
        and result["result"] == (
            "OK" if expected_success else None
        )
    )

    return {
        "test_id": test_id,
        "test_input": description,
        "expected_result": (
            f"Success={expected_success}, "
            f"Attempts={expected_attempts}, "
            f"Delays={expected_delays}"
        ),
        "actual_result": (
            f"Success={result['success']}, "
            f"Attempts={result['attempts']}, "
            f"Delays={delays}"
        ),
        "errors": str(result["errors"]),
        "status": "PASS" if passed else "FAIL"
    }


results = [
    run_test(
        "T01", "Normal successful request",
        ["OK"],
        True, 1, []
    ),
    run_test(
        "T02", "Temporary server error followed by success",
        [SimulatedAPIError(503), "OK"],
        True, 2, [2]
    ),
    run_test(
        "T03", "Permanent authentication error",
        [SimulatedAPIError(401)],
        False, 1, []
    ),
    run_test(
        "T04", "Persistent server errors",
        [SimulatedAPIError(503)] * 3,
        False, 3, [2, 4]
    ),
    run_test(
        "T05", "Rate limit and timeout followed by success",
        [SimulatedAPIError(429), TimeoutError(), "OK"],
        True, 3, [2, 4]
    )
]

output = ROOT / "evaluation/week7_enhancement_checks.csv"

with output.open("w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(
        file, fieldnames=results[0].keys()
    )
    writer.writeheader()
    writer.writerows(results)

for result in results:
    print(
        result["test_id"],
        result["test_input"],
        result["status"],
        sep=" | "
    )

print("\nPassed:", sum(r["status"] == "PASS" for r in results))
print("Total:", len(results))
print("Evidence saved:", output)