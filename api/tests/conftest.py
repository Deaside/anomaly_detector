import pytest


@pytest.fixture
def valid_detection_request_data():
    return {
        "metric_name": "cpu_usage",
        "start_time": "2026-12-08T12:00:00Z",
        "interval_seconds": 60,
        "values": [10, 20, 30, 40, 50],
    }


@pytest.fixture
def valid_detection_response_data():
    return {
        "metric_name": "cpu_usage",
        "algorithm": "iqr",
        "total_count": 5,
        "anomaly_count": 1,
        "anomalies": [
            {"index": 4, "timestamp": "2026-12-08T12:04:00Z", "value": 100.0}
        ],
    }
