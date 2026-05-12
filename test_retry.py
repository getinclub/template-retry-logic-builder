# pyrefly: ignore [missing-import]
import pytest
from unittest.mock import patch
from retry import simulate_api_call, call_with_retry

def test_simulate_api_call_distribution():
    failures = 0
    for _ in range(1000):
        try:
            result = simulate_api_call()
            if result != "Success":
                failures += 1
        except Exception:
            failures += 1
            
    # Should be around 700 out of 1000
    assert 600 < failures < 800, "Failure rate should be approximately 70%"

@patch('retry.time.sleep')
@patch('retry.simulate_api_call')
def test_call_with_retry_all_fail(mock_api, mock_sleep):
    # Force API to always fail
    mock_api.side_effect = Exception("API Error")
    
    result, wait_times = call_with_retry(max_attempts=5)
    
    assert mock_api.call_count == 5, "Must attempt exactly 5 times"
    assert result == "Failed", "Should return 'Failed' after max attempts"
    assert len(wait_times) == 5, "Should log 5 wait times for 5 failures"
    
    # Check exponential backoff logic (1, 2, 4, 8, 16) + jitter
    for i, wait in enumerate(wait_times):
        base_wait = 2 ** i
        assert base_wait <= wait < base_wait + 0.5, f"Wait time {wait} for attempt {i} is incorrect (expected base {base_wait} + jitter)"

@patch('retry.time.sleep')
@patch('retry.simulate_api_call')
def test_call_with_retry_succeeds_eventually(mock_api, mock_sleep):
    # Fails 2 times, then succeeds
    mock_api.side_effect = [Exception("Error"), Exception("Error"), "Success"]
    
    result, wait_times = call_with_retry(max_attempts=5)
    
    assert mock_api.call_count == 3, "Must attempt exactly 3 times"
    assert result == "Success", "Should return 'Success' when API eventually works"
    assert len(wait_times) == 2, "Should log 2 wait times since it failed twice"
