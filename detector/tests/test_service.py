from datetime import timedelta

import pytest
from schemas import DetectionRequest
from service import detect_anomalies


@pytest.mark.parametrize(
    "values, expected_indices, interval_seconds",
    [
        ([10, 11, 12, 13, 14], [], 60),
        ([100, 10, 10, 10, 10], [0], 60),
        ([10, 10, 100, 10, 10], [2], 30),
        ([10, 10, 10, 10, 100], [4], 15),
        ([10, 100, 10, 10, -50, 10, 10], [1, 4], 120),
    ],
)
def test_detect_anomalies(
    values, expected_indices, interval_seconds, valid_detection_request_data
):
    valid_detection_request_data["values"] = values
    valid_detection_request_data["interval_seconds"] = interval_seconds
    request = DetectionRequest(**valid_detection_request_data)
    response = detect_anomalies(request)
    actual_indices = [anomaly.index for anomaly in response.anomalies]
    assert response.metric_name == request.metric_name
    assert response.algorithm == "iqr"
    assert response.total_count == len(values)
    assert response.anomaly_count == len(expected_indices)
    assert actual_indices == expected_indices
    for anomaly in response.anomalies:
        assert anomaly.value == values[anomaly.index]
        assert anomaly.timestamp == request.start_time + timedelta(
            seconds=anomaly.index * interval_seconds
        )
