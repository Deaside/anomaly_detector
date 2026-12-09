import pytest
from pydantic import ValidationError
from schemas import Anomaly, DetectionRequest, DetectionResponse


@pytest.mark.parametrize(
    "field, value",
    [
        ("metric_name", ""),
        ("start_time", "2026-12-08T12:00:00"),
        ("interval_seconds", 0),
        ("values", [10, 20]),
        ("interval_seconds", -1),
        ("values", [10] * 101),
        ("values", [10, 20, 30, 20, float("inf")]),
        ("values", [10, 20, 30, 20, float("nan")]),
    ],
)
def test_invalid_detection_request(field, value, valid_detection_request_data):
    valid_detection_request_data[field] = value
    with pytest.raises(ValidationError):
        DetectionRequest(**valid_detection_request_data)


@pytest.mark.parametrize("count", [5, 10, 100])
def test_valid_detection_request(count, valid_detection_request_data):
    valid_detection_request_data["values"] = [10] * count
    request = DetectionRequest(**valid_detection_request_data)
    assert len(request.values) == count
    assert request.values == valid_detection_request_data["values"]


@pytest.mark.parametrize(
    "anomaly_count, anomalies",
    [(1, [Anomaly(index=4, timestamp="2026-12-08T12:04:00Z", value=100)]), (0, [])],
)
def test_valid_detection_response(
    anomaly_count, anomalies, valid_detection_response_data
):
    valid_detection_response_data["anomaly_count"] = anomaly_count
    valid_detection_response_data["anomalies"] = anomalies
    response = DetectionResponse(**valid_detection_response_data)
    assert response.anomaly_count == anomaly_count
    assert len(response.anomalies) == anomaly_count
    assert response.anomalies == anomalies
    assert response.total_count == 5


@pytest.mark.parametrize(
    "anomaly_count, anomalies",
    [
        (1, []),
        (2, [Anomaly(index=4, timestamp="2026-12-08T12:04:00Z", value=100)]),
        (
            6,
            [
                Anomaly(index=4, timestamp="2026-12-08T12:04:00Z", value=100)
                for _ in range(6)
            ],
        ),
        (1, [Anomaly(index=6, timestamp="2026-12-08T12:04:00Z", value=100)]),
    ],
)
def test_invalid_detection_response(
    anomaly_count, anomalies, valid_detection_response_data
):
    valid_detection_response_data["anomaly_count"] = anomaly_count
    valid_detection_response_data["anomalies"] = anomalies
    with pytest.raises(ValidationError):
        DetectionResponse(**valid_detection_response_data)


@pytest.mark.parametrize(
    "index, timestamp, value",
    [
        (-1, "2026-12-08T12:04:00Z", 100),
        (3, "2026-12-08T12:04:00", 100),
        (2, "2026-12-08T12:04:00Z", float("inf")),
        (2, "2026-12-08T12:04:00Z", float("nan")),
    ],
)
def test_invalid_anomaly(index, timestamp, value):
    with pytest.raises(ValidationError):
        Anomaly(index=index, timestamp=timestamp, value=value)
