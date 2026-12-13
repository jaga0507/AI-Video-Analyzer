import json
import time
from datetime import datetime, timezone

from dotenv import dotenv_values
from groq import Groq

from week5_run_eval import (
    load_evaluation,
    build_prompt,
    run_groq,
    validate_response,
    OUTPUT_DIR,
    ENV_FILE,
    MODELS,
    TEMPERATURE,
    MAX_OUTPUT_TOKENS,
    PROMPT_VERSION,
)

BASELINE_FILE = (
    OUTPUT_DIR / "groq_20261213_131233_741863.json"
)

WAIT_SECONDS = 15


def main():
    items = load_evaluation()

    with BASELINE_FILE.open("r", encoding="utf-8") as f:
        baseline = json.load(f)

    failed_ids = {
        result["item_id"]
        for result in baseline
        if result["status"] == "ERROR"
        and result["failure_type"] == "RateLimitError"
    }

    retry_items = [
        item for item in items
        if item["id"] in failed_ids
    ]

    if not retry_items:
        print("No rate-limited items to retry.")
        return

    config = dotenv_values(ENV_FILE)
    api_key = config.get("GROQ_API_KEY")

    if not api_key:
        raise RuntimeError("GROQ_API_KEY is missing.")

    client = Groq(
        api_key=api_key,
        max_retries=0,
    )

    model = MODELS["groq"]

    run_id = datetime.now(timezone.utc).strftime(
        "%Y%m%d_%H%M%S_%f"
    )

    output_file = OUTPUT_DIR / f"groq_recovery_{run_id}.json"

    results = []

    print("=" * 60)
    print("WEEK 5 GROQ RECOVERY EVALUATION")
    print("=" * 60)
    print(f"Model: {model}")
    print(f"Retry items: {len(retry_items)}")
    print(f"Waiting interval: {WAIT_SECONDS} seconds")
    print(f"Baseline: {BASELINE_FILE.name}")

    for index, item in enumerate(retry_items):

        if index > 0:
            print(f"Waiting {WAIT_SECONDS} seconds...")
            time.sleep(WAIT_SECONDS)

        result = {
            "item_id": item["id"],
            "category": item["category"],
            "provider": "groq",
            "model": model,
            "run_id": run_id,
            "prompt_version": PROMPT_VERSION,
            "temperature": TEMPERATURE,
            "max_output_tokens": MAX_OUTPUT_TOKENS,
            "run_type": "rate_limit_recovery",
            "baseline_file": BASELINE_FILE.name,
            "waiting_interval_seconds": WAIT_SECONDS,
            "status": "Not Tested",
            "output": None,
            "json_valid": False,
            "latency_seconds": None,
            "input_tokens": None,
            "output_tokens": None,
            "total_tokens": None,
            "reported_model_version": None,
            "score": None,
            "failure_type": None,
            "error": None,
        }

        prompt = build_prompt(item)
        start = time.perf_counter()

        try:
            response = run_groq(client, prompt)

            result.update(response)
            result["status"] = "OK"

            result["json_valid"] = validate_response(
                result["output"]
            )

            if not result["json_valid"]:
                result["failure_type"] = (
                    "invalid_response_format"
                )

        except Exception as exc:
            result["status"] = "ERROR"
            result["failure_type"] = type(exc).__name__
            result["error"] = str(exc).replace(
                api_key, "[REDACTED]"
            )

        result["latency_seconds"] = round(
            time.perf_counter() - start, 3
        )

        results.append(result)

        with output_file.open("w", encoding="utf-8") as f:
            json.dump(
                results,
                f,
                indent=4,
                ensure_ascii=False,
            )

        print(
            f"{result['item_id']} | "
            f"{result['status']} | "
            f"{result['latency_seconds']} seconds | "
            f"JSON valid: {result['json_valid']}"
        )

    completed = sum(
        r["status"] == "OK" for r in results
    )

    errors = sum(
        r["status"] == "ERROR" for r in results
    )

    valid_json = sum(
        r["json_valid"] for r in results
    )

    print("\n" + "=" * 60)
    print("RECOVERY SUMMARY")
    print("=" * 60)
    print(f"Planned retries: {len(retry_items)}")
    print(f"Attempted: {len(results)}")
    print(f"Completed: {completed}")
    print(f"Errors: {errors}")
    print(f"Valid JSON responses: {valid_json}")
    print("Scored: 0 (pending assessment)")
    print(f"Results saved to: {output_file}")


if __name__ == "__main__":
    main()