## utils/retry.py

import time
import logging
from functools import wraps
from typing import Tuple, Type

log = logging.getLogger("demo.retry")

def retry(
    times: int = 3,
    delay: float = 1.0,
    backoff: float = 1.0,  # e.g., 2.0 for exponential backoff
    exceptions: Tuple[Type[BaseException], ...] = (Exception,),
    logger: logging.Logger | None = None,
):
    """
    Retry a function on specific exceptions.
    - times: total attempts
    - delay: initial sleep between attempts (seconds)
    - backoff: multiplier for delay (1.0 = constant delay, 2.0 = exponential)
    - exceptions: tuple of exception types that should trigger a retry
    """
    _log = logger or log

    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            sleep = delay
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except exceptions as e:
                    if attempt == times:
                        # Final failure: log once with stack trace, then re-raise the *current* exception
                        _log.error(
                            "Attempt %d/%d failed; giving up: %r",
                            attempt, times, e, exc_info=True
                        )
                        raise  # re-raises the current exception
                    # Not the last attempt: warn and retry after sleeping
                    _log.warning(
                        "Attempt %d/%d failed: %r. Retrying in %.2fs",
                        attempt, times, e, sleep
                    )
                    time.sleep(sleep)
                    sleep *= backoff if backoff > 0 else 1.0
        return wrapper
    return decorator
