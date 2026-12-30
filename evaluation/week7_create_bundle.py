import json
import sys
import hashlib
import platform
from datetime import datetime
from pathlib import Path
from importlib.metadata import version

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.ai_service import CONFIG, SCHEMA_VERSION, CONTROL_VERSION
from src.ai_service_v2 import RETRY_POLICY


artifacts = [
    "src/ai_service.py",
    "src/ai_service_v2.py",
    "src/retry_handler.py",
    "config/context_policy_v1.json",
    "config/integration_configs_v1.json",
    "config/guardrail_policy_v1.json",
    "config/response_schema_v1.json",
    "config/retry_policy_v1.json",
    "config/integration_bundle_v1.json",
    "evaluation/week7_test_enhancement.py",
    "evaluation/week7_enhancement_checks.csv",
    "evaluation/week7_evaluate_v2.py",
    "evaluation/week7_v2_results.csv",
    "evaluation/week6_integration_results.csv",
    "evaluation/week7_final_verification.py",
    "evaluation/week7_final_verification.json",
    "evaluation/week7_create_bundle.py"
]

hashes = {}
missing = []

for artifact in artifacts:
    path = ROOT / artifact

    if path.is_file():
        hashes[artifact] = hashlib.sha256(
            path.read_bytes()
        ).hexdigest()
    else:
        missing.append(artifact)


if missing:
    print("Missing artifacts:")
    for item in missing:
        print("-", item)

    raise FileNotFoundError(
        "Resolve missing artifacts before creating bundle."
    )


bundle = {
    "bundle_id": "week7-v2-bundle",
    "bundle_version": "2.0",
    "application_version": "V2",
    "parent_bundle": "config/integration_bundle_v1.json",
    "created_at": datetime.now().astimezone().isoformat(),

    "application": {
        "name": "AI Trending Video Analyzer",
        "implementation": "src/ai_service_v2.py",
        "entry_point": "integrated_service",
        "baseline": "src/ai_service.py"
    },

    "model": {
        "provider": "Google Gemini",
        "model_id": CONFIG["model"],
        "immutable_model_revision": "Not verified",
        "prompt_configuration":
            CONFIG["promoted_configuration"],
        "temperature": CONFIG["temperature"],
        "max_output_tokens": CONFIG["max_output_tokens"],
        "response_mime_type": CONFIG["response_mime_type"]
    },

    "runtime": {
        "python": platform.python_version(),
        "google-genai": version("google-genai"),
        "python-dotenv": version("python-dotenv"),
        "platform": platform.system()
    },

    "enhancement": {
        "name": "Controlled API Retry and Error Recovery",
        "implementation": "src/retry_handler.py",
        "configuration": "config/retry_policy_v1.json",
        "policy_version": RETRY_POLICY["version"],
        "max_attempts": RETRY_POLICY["max_attempts"],
        "initial_delay_seconds":
            RETRY_POLICY["initial_delay_seconds"],
        "backoff_multiplier": 2,
        "retryable_http_codes": [429, 500, 502, 503, 504],
        "failure_action": "REVIEW",
        "sdk_retry_attempts_configured": 1
    },

    "controls": {
        "context_policy": "context-policy-v1.0",
        "schema_version": SCHEMA_VERSION,
        "guardrail_version": CONTROL_VERSION,
        "input_validation": True,
        "output_validation": True,
        "controlled_failure_response": True
    },

    "evaluation": {
        "baseline": "evaluation/week6_integration_results.csv",
        "results": "evaluation/week7_v2_results.csv",
        "original_cases_not_tested": 10,
        "synthetic_cases": 10,
        "synthetic_task_passed": 9,
        "synthetic_task_accuracy": 0.90,
        "synthetic_execution_reliability": 1.0,
        "schema_compliance": 1.0,
        "live_schema_valid_responses": 13,
        "security_tests_passed": 8,
        "security_tests_total": 8,
        "actual_retry_recoveries": 3,
        "actual_cases_requiring_retry": 3,
        "simulated_failure_tests_passed": 3,
        "simulated_failure_tests_total": 3,
        "median_synthetic_latency_seconds": 5.4455,
        "final_verification_passed": 3,
        "final_verification_total": 3,
        "total_records": 31,
        "passed": 20,
        "failed": 1,
        "not_tested": 10
    },

    "data_governance": {
        "evaluation_scope": "Synthetic practice only",
        "vadb_external_processing_authorisation":
            "Unresolved",
        "original_project_evaluation": "NOT_TESTED",
        "private_outputs_committed": False
    },

    "readiness": {
        "status": "PROVISIONAL",
        "decision": "Ready for further development",
        "limitations": [
            "Original VADB evaluation not completed",
            "Small synthetic evaluation set",
            "Recommendation actionability below threshold in P03",
            "Increased response latency",
            "Total API cost not verified",
            "Full multimodal accuracy not established"
        ]
    },

    "artifact_sha256": hashes,
    "hash_scope": "Local file bytes at bundle creation"
}


output = ROOT / "config/week7_v2_bundle.json"

output.write_text(
    json.dumps(bundle, indent=2),
    encoding="utf-8"
)

print("V2 configuration bundle created.")
print("Bundle version:", bundle["bundle_version"])
print("Application version:", bundle["application_version"])
print("Model:", CONFIG["model"])
print("Artifacts hashed:", len(hashes))
print("Missing artifacts:", len(missing))
print("Readiness:", bundle["readiness"]["status"])
print("Saved:", output)