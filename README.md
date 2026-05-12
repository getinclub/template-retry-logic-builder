# Retry Logic Simulator

## Objective
Production AI apps must gracefully handle network "hiccups" like API timeouts, rate limits, or dropped connections. 

Your task is to build a robust **Exponential Backoff** retry mechanism. 

## Instructions
1. Open `retry.py`.
2. Implement `simulate_api_call()` so that it throws a generic `Exception` exactly 70% of the time. (Hint: use `random.random()`).
3. Implement `call_with_retry(max_attempts)`. It must wrap the API call in a loop.
4. If the call fails, you must wait before retrying. The wait time formula is: `(2 ** attempt) + jitter`. 
    - `attempt` starts at `0`.
    - `jitter` is a random float between `0.0` and `0.5` seconds.
5. You must call `time.sleep(wait_time)` to actually block the thread.
6. Keep track of all the `wait_time` values for failed attempts in a list.
7. Return `("Success", wait_times)` if the API eventually succeeds. Return `("Failed", wait_times)` if it exceeds `max_attempts`.
8. Run tests using `pytest` to verify your implementation.

## Setup
```bash
pip install -r requirements.txt
```

## Running Tests
```bash
pytest test_retry.py
```
