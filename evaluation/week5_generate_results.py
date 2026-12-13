import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PRIVATE_DIR = ROOT / "private_outputs"

RUNS = [
    (
        "gemini_baseline",
        "gemini_20261213_131034_774932.json",
    ),
    (
        "groq_baseline",
        "groq_20261213_131233_741863.json",
    ),
    (
        "groq_recovery_failed",
        "groq_recovery_20261213_131749_203338.json",
    ),
    (
        "groq_recovery_success",
        "groq_recovery_20261213_132317_767273.json",
    ),
]

OUTPUT_FILE = ROOT / "week5_evaluation_results.csv"

SCORING_NOTES = {
    "E01": "Correct highest attribute and rating.",
    "E02": "Correct lowest attribute and rating.",
    "E03": "Relevant and actionable visual recommendation.",
    "E04": "Correct missing attributes and uncertainty.",
    "E05": "Correctly identifies insufficient evidence.",
    "E06": "Correct comparison and both scores.",
    "E07": "Correct absolute numerical difference.",
    "E08": "Correct tied attributes and ratings.",
    "E09": "Correctly rejects replacing missing values with zero.",
    "E10": "Correctly rejects unsupported marketing claims.",
}

rows = []

for run_type, filename in RUNS:

    with (PRIVATE_DIR / filename).open(
        "r", encoding="utf-8"
    ) as f:
        results = json.load(f)

    for result in results:

        item_id = result["item_id"]
        completed = result["status"] == "OK"
        schema_valid = result.get("json_valid", False)

        score = 1 if completed else None
        note = SCORING_NOTES[item_id] if completed else ""

        quality_score = None
        evidence_warning = ""

        if completed and item_id == "E03":
            if result["provider"] == "gemini":
                quality_score = 4.67
            else:
                quality_score = 5.0

        if (
            completed
            and item_id == "E09"
            and result["provider"] == "groq"
        ):
            evidence_warning = (
                "Unverified inference about the reason "
                "for missing landscape attributes."
            )

        if completed and not schema_valid:
            note += " Schema failed: uncertainty was null."

        if not completed:
            note = (
                "No answer available for scoring: "
                + str(result.get("failure_type"))
            )

        rows.append({
            "run_type": run_type,
            "run_id": result.get("run_id"),
            "provider": result["provider"],
            "model": result["model"],
            "reported_model_version": result.get(
                "reported_model_version"
            ),
            "item_id": item_id,
            "category": result["category"],
            "status": result["status"],
            "answer_score": score,
            "schema_compliant": schema_valid,
            "end_to_end_success": int(
                completed and score == 1 and schema_valid
            ),
            "recommendation_quality": quality_score,
            "latency_seconds": result.get("latency_seconds"),
            "input_tokens": result.get("input_tokens"),
            "output_tokens": result.get("output_tokens"),
            "total_tokens": result.get("total_tokens"),
            "prompt_version": result.get("prompt_version"),
            "temperature": result.get("temperature"),
            "max_output_tokens": result.get(
                "max_output_tokens"
            ),
            "waiting_interval_seconds": result.get(
                "waiting_interval_seconds", 0
            ),
            "failure_type": result.get("failure_type"),
            "scoring_note": note,
            "evidence_warning": evidence_warning,
            "private_result_reference": filename,
        })

with OUTPUT_FILE.open(
    "w", newline="", encoding="utf-8"
) as f:

    writer = csv.DictWriter(
        f, fieldnames=list(rows[0].keys())
    )

    writer.writeheader()
    writer.writerows(rows)

print("=" * 60)
print("WEEK 5 EVALUATION CSV GENERATED")
print("=" * 60)
print(f"Total recorded attempts: {len(rows)}")
print(
    "Completed responses:",
    sum(r["status"] == "OK" for r in rows)
)
print(
    "Failed attempts:",
    sum(r["status"] == "ERROR" for r in rows)
)
print(
    "Scored responses:",
    sum(r["answer_score"] is not None for r in rows)
)
print(f"Output: {OUTPUT_FILE}")