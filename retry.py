import random
import time

def simulate_api_call() -> str:
    """
    Simulates an API call that fails 70% of the time.
    Raises an Exception randomly. Returns "Success" otherwise.
    """
    # TODO: Implement 70% failure rate using random
    pass

def call_with_retry(max_attempts: int = 5) -> tuple[str, list[float]]:
    """
    Wraps simulate_api_call in a retry loop with exponential backoff and jitter.
    If it fails, wait (2 ** attempt) + random_jitter seconds before retrying.
    Jitter should be a random float between 0 and 0.5 (0-500ms).
    Attempt starts at 0 (so first wait is 1 + jitter).
    
    Track the wait times for each failed attempt in a list.
    If it succeeds, return ("Success", wait_times).
    If it fails after max_attempts, return ("Failed", wait_times).
    
    Returns: Tuple[str, List[float]]
    """
    wait_times = []
    # TODO: Implement retry loop with exponential backoff and jitter
    pass
