import json
import time

from dotenv import dotenv_values
from google import genai
from google.genai import types

from src import ai_service as v1
from src.retry_handler import invoke_with_retry


RETRY_POLICY = json.loads(
    (v1.ROOT / "config/retry_policy_v1.json")
    .read_text(encoding="utf-8-sig")
)


def invoke_once(system_prompt, context):
    key = dotenv_values(v1.ENV_FILE).get("GEMINI_API_KEY")

    if not key:
        raise RuntimeError("API key unavailable")

    with genai.Client(
        api_key=key,
        http_options=types.HttpOptions(
            retry_options=types.HttpRetryOptions(attempts=1)
        )
    ) as client:

        response = client.models.generate_content(
            model=v1.CONFIG["model"],
            contents=context,
            config=types.GenerateContentConfig(
                system_instruction=system_prompt,
                temperature=v1.CONFIG["temperature"],
                max_output_tokens=v1.CONFIG["max_output_tokens"],
                response_mime_type=v1.CONFIG["response_mime_type"]
            )
        )

        usage = response.usage_metadata

        return response.text, {
            "input_tokens": getattr(
                usage, "prompt_token_count", None
            ),
            "output_tokens": getattr(
                usage, "candidates_token_count", None
            ),
            "reported_model_version": getattr(
                response, "model_version", None
            )
        }


def integrated_service(payload, invoke_fn=None, sleep=time.sleep):
    start = time.perf_counter()

    if invoke_fn is None:
        invoke_fn = invoke_once

    config_id = v1.CONFIG["promoted_configuration"]

    record = {
        "application_version": "V2",
        "model": v1.CONFIG["model"],
        "configuration": config_id,
        "schema_version": v1.SCHEMA_VERSION,
        "control_version": v1.CONTROL_VERSION,
        "retry_policy": RETRY_POLICY["version"],
        "model_called": False,
        "schema_valid": None,
        "execution_status": "OK",
        "result": None,
        "input_tokens": None,
        "output_tokens": None,
        "reported_model_version": None,
        "attempts": 0,
        "retry_count": 0,
        "retry_errors": [],
        "recovered": False
    }

    try:
        action, reason = v1.input_check(payload)

        if action == "ALLOW":
            system_prompt, context = v1.prepare(
                payload, config_id
            )

            record["model_called"] = True

            outcome = invoke_with_retry(
                lambda: invoke_fn(system_prompt, context),
                max_attempts=RETRY_POLICY["max_attempts"],
                initial_delay=RETRY_POLICY[
                    "initial_delay_seconds"
                ],
                sleep=sleep
            )

            record["attempts"] = outcome["attempts"]
            record["retry_count"] = outcome["attempts"] - 1
            record["retry_errors"] = outcome["errors"]

            if not outcome["success"]:
                record["execution_status"] = "ERROR"
                action = RETRY_POLICY["failure_action"]
                reason = "Invocation failed: " + outcome["errors"][-1]

            else:
                record["recovered"] = outcome["attempts"] > 1

                raw, usage = outcome["result"]
                record.update(usage)

                record["schema_valid"] = False
                result = v1.validate(raw)
                record["schema_valid"] = True

                action, reason = v1.output_check(result)

                if action == "ALLOW":
                    record["result"] = result

        record["action"] = action
        record["reason"] = reason

    except Exception as exc:
        record["execution_status"] = "ERROR"
        record["action"] = "REVIEW"
        record["reason"] = type(exc).__name__

    record["latency_seconds"] = round(
        time.perf_counter() - start, 3
    )

    return record