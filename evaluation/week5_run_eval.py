
import argparse
import json
import time
from datetime import datetime, timezone
from pathlib import Path

from dotenv import dotenv_values
from google import genai
from google.genai import types
from groq import Groq


# ==========================================================
# Configuration
# ==========================================================

ROOT = Path(__file__).resolve().parents[1]

EVAL_FILE = ROOT / "evaluation/week5_private_eval.json"

OUTPUT_DIR = ROOT / "evaluation/private_outputs"

ENV_FILE = (
    ROOT.parent
    / "AI-Video-Analyzer-Development"
    / ".env"
)

MODELS = {
    "gemini": "gemini-3.5-flash-lite",
    "groq": "qwen/qwen3.8-27b"
}

TEMPERATURE = 0.0
MAX_OUTPUT_TOKENS = 1024

PROMPT_VERSION = "week5-v1.0"

SYSTEM_PROMPT = """
You are an evidence-based video marketing analysis assistant.

Answer the supplied question using only the provided evidence.

Rules:
1. Do not invent information.
2. Distinguish missing information from zero values.
3. Acknowledge insufficient evidence when necessary.
4. Support conclusions using the supplied evidence.
5. Do not infer actual video content or marketing performance
   from aesthetic ratings alone.
6. Return a valid JSON object without Markdown code fences.

Use the following response structure:
{
    "answer": "...",
    "supporting_evidence": ["..."],
    "uncertainty": "..."
}
""".strip()


# ==========================================================
# Evaluation loading and validation
# ==========================================================

def load_evaluation():

    with EVAL_FILE.open("r", encoding="utf-8") as f:
        items = json.load(f)

    expected_ids = {
        f"E{i:02d}" for i in range(1, 11)
    }

    actual_ids = {
        item["id"] for item in items
    }

    if len(items) != 10 or actual_ids != expected_ids:
        raise ValueError(
            "Expected exactly 10 items: E01-E10."
        )

    required_fields = {
        "id",
        "question",
        "evidence",
        "ground_truth",
        "scoring_note",
        "category",
        "metric"
    }

    for item in items:
        if not required_fields.issubset(item):
            raise ValueError(
                f"Missing fields in {item['id']}"
            )

    return items


def build_prompt(item):

    # Only question and evidence are transmitted.
    # Ground truth and scoring criteria remain local.

    model_input = {
        "question": item["question"],
        "evidence": item["evidence"]
    }

    return json.dumps(
        model_input,
        indent=2,
        ensure_ascii=False,
        allow_nan=False
    )


# ==========================================================
# Model inference
# ==========================================================

def run_gemini(client, prompt):

    response = client.models.generate_content(
        model=MODELS["gemini"],
        contents=prompt,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT,
            temperature=TEMPERATURE,
            max_output_tokens=MAX_OUTPUT_TOKENS,
            response_mime_type="application/json"
        )
    )

    usage = response.usage_metadata

    return {
        "output": response.text,
        "input_tokens": getattr(
            usage, "prompt_token_count", None
        ),
        "output_tokens": getattr(
            usage, "candidates_token_count", None
        ),
        "total_tokens": getattr(
            usage, "total_token_count", None
        ),
        "reported_model_version": getattr(
            response, "model_version", None
        )
    }


def run_groq(client, prompt):

    response = client.chat.completions.create(
        model=MODELS["groq"],
        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=TEMPERATURE,
        max_completion_tokens=MAX_OUTPUT_TOKENS
    )

    usage = response.usage

    return {
        "output": response.choices[0].message.content,
        "input_tokens": getattr(
            usage, "prompt_tokens", None
        ),
        "output_tokens": getattr(
            usage, "completion_tokens", None
        ),
        "total_tokens": getattr(
            usage, "total_tokens", None
        ),
        "reported_model_version": response.model
    }


# ==========================================================
# Response validation
# ==========================================================

def validate_response(output):

    if not output:
        return False

    try:
        parsed = json.loads(output)

        if not isinstance(parsed, dict):
            return False

        return (
            isinstance(parsed.get("answer"), str)
            and isinstance(
                parsed.get("supporting_evidence"), list
            )
            and all(
                isinstance(value, str)
                for value in parsed["supporting_evidence"]
            )
            and isinstance(
                parsed.get("uncertainty"), str
            )
        )

    except (json.JSONDecodeError, TypeError):
        return False


# ==========================================================
# Local validation
# ==========================================================

def validate_only(items):

    print("=" * 60)
    print("WEEK 5 EVALUATION VALIDATION")
    print("=" * 60)

    print("Evaluation file:", EVAL_FILE)
    print("Total items:", len(items))
    print("Gemini model:", MODELS["gemini"])
    print("Groq model:", MODELS["groq"])
    print("Temperature:", TEMPERATURE)
    print("Maximum output tokens:", MAX_OUTPUT_TOKENS)
    print("Prompt version:", PROMPT_VERSION)

    categories = set()

    for item in items:

        prompt = build_prompt(item)
        payload = json.loads(prompt)

        assert set(payload.keys()) == {
            "question", "evidence"
        }

        categories.add(item["category"])

        print(
            item["id"],
            "-",
            item["category"],
            "- PASS"
        )

    print("\nEvaluation categories:", len(categories))
    print("Unique item IDs: PASS")
    print("Prompt field isolation: PASS")
    print("JSON input validation: PASS")
    print("API calls made: 0")

    print("\nWEEK 5 LOCAL VALIDATION: PASS")


# ==========================================================
# Controlled evaluation
# ==========================================================

def run_evaluation(items, provider):

    credentials = dotenv_values(ENV_FILE)

    if provider == "gemini":

        api_key = credentials.get("GEMINI_API_KEY")

        if not api_key:
            raise ValueError("GEMINI_API_KEY is missing.")

        client = genai.Client(api_key=api_key)
        inference = run_gemini

    else:

        api_key = credentials.get("GROQ_API_KEY")

        if not api_key:
            raise ValueError("GROQ_API_KEY is missing.")

        client = Groq(
            api_key=api_key,
            max_retries=0
        )

        inference = run_groq

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    run_id = datetime.now(timezone.utc).strftime(
        "%Y%m%d_%H%M%S_%f"
    )

    output_file = (
        OUTPUT_DIR / f"{provider}_{run_id}.json"
    )

    results = []

    print("=" * 60)
    print("WEEK 5 CONTROLLED EVALUATION")
    print("=" * 60)

    print("Provider:", provider)
    print("Model:", MODELS[provider])
    print("Evaluation items:", len(items))

    for item in items:

        prompt = build_prompt(item)

        result = {
            "item_id": item["id"],
            "category": item["category"],
            "provider": provider,
            "model": MODELS[provider],
            "run_id": run_id,
            "prompt_version": PROMPT_VERSION,
            "temperature": TEMPERATURE,
            "max_output_tokens": MAX_OUTPUT_TOKENS,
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
            "error": None
        }

        start = time.perf_counter()

        try:

            response = inference(client, prompt)

            result["latency_seconds"] = round(
                time.perf_counter() - start, 3
            )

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

            result["latency_seconds"] = round(
                time.perf_counter() - start, 3
            )

            result["status"] = "ERROR"

            result["failure_type"] = type(exc).__name__

            result["error"] = str(exc).replace(
                api_key, "[REDACTED]"
            )

        results.append(result)

        # Save after every item to preserve partial results.
        with output_file.open(
            "w", encoding="utf-8"
        ) as f:

            json.dump(
                results,
                f,
                indent=2,
                ensure_ascii=False,
                allow_nan=False
            )

        print(
            item["id"],
            "|", result["status"],
            "|", result["latency_seconds"], "seconds",
            "| JSON valid:", result["json_valid"]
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
    print("EVALUATION SUMMARY")
    print("=" * 60)

    print("Planned:", len(items))
    print("Attempted:", len(results))
    print("Completed:", completed)
    print("Errors:", errors)
    print("Valid JSON responses:", valid_json)
    print("Scored: 0 (pending assessment)")
    print("Results saved to:", output_file)


# ==========================================================
# Entry point
# ==========================================================

def main():

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--provider",
        choices=["gemini", "groq"]
    )

    parser.add_argument(
        "--execute",
        action="store_true"
    )

    args = parser.parse_args()

    items = load_evaluation()

    if not args.execute:
        validate_only(items)
        return

    if not args.provider:
        parser.error(
            "--provider is required with --execute"
        )

    run_evaluation(items, args.provider)


if __name__ == "__main__":
    main()
