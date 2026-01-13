import time
import functools
from typing import Callable


def measure_time(func: Callable):
    """
    Decorator that measures execution time of a function
    and logs the duration using the instance logger.
    """

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start_time = time.perf_counter()
        result = func(*args, **kwargs)
        duration = time.perf_counter() - start_time

        # Assumes first arg is `self` and has `logger`
        self = args[0]
        logger = getattr(self, "logger", None)

        if logger:
            logger.info(f"{func.__name__} took {duration:.3f} sec")

        return result

    return wrapper
