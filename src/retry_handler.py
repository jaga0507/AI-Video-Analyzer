import time

RETRYABLE_CODES = {429, 500, 502, 503, 504}


def is_retryable(error):
    code = getattr(error, "code", None)

    return (
        code in RETRYABLE_CODES
        or isinstance(error, (TimeoutError, ConnectionError))
    )


def invoke_with_retry(operation, max_attempts=3,
                      initial_delay=2, sleep=time.sleep):

    if max_attempts < 1:
        raise ValueError("At least one attempt is required")

    errors = []

    for attempt in range(1, max_attempts + 1):
        try:
            result = operation()

            return {
                "success": True,
                "result": result,
                "attempts": attempt,
                "errors": errors
            }

        except Exception as error:
            errors.append(type(error).__name__)

            if not is_retryable(error) or attempt == max_attempts:
                return {
                    "success": False,
                    "result": None,
                    "attempts": attempt,
                    "errors": errors
                }

            sleep(initial_delay * (2 ** (attempt - 1)))