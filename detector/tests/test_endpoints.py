import pytest
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "service": "detector"}


@pytest.mark.parametrize(
    "values, expected_indices, http_status",
    [([10, 11, 12, 13, 14], [], 200), ([10, 10, 10, 10, 100], [4], 200)],
)
def test_valid_detect(
    values, expected_indices, http_status, valid_detection_request_data
):
    data = valid_detection_request_data
    data["values"] = values
    response = client.post("/detect", json=data)
    assert response.status_code == http_status
    body = response.json()
    assert body["metric_name"] == data["metric_name"]
    assert body["algorithm"] == "iqr"
    assert body["total_count"] == len(values)
    assert body["anomaly_count"] == len(expected_indices)
    assert [anomaly["index"] for anomaly in body["anomalies"]] == expected_indices


def test_invalid_detect(valid_detection_request_data):
    data = valid_detection_request_data
    data["values"] = [10, 20]
    response = client.post("/detect", json=data)
    assert response.status_code == 422
    assert "detail" in response.json()
