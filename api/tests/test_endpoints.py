import httpx
import pytest
from fastapi.testclient import TestClient
from main import DETECTOR_URL, app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "service": "api"}


def test_invalid_detect(valid_detection_request_data):
    data = valid_detection_request_data
    data["values"] = [10, 20]
    response = client.post("/detect", json=data)
    assert response.status_code == 422
    assert "detail" in response.json()


def test_valid_detect(
    monkeypatch, valid_detection_request_data, valid_detection_response_data
):
    def fake_post(url, json, timeout):
        assert url == f"{DETECTOR_URL}/detect"
        assert json == valid_detection_request_data
        assert timeout == 5.0
        return httpx.Response(
            status_code=200,
            json=valid_detection_response_data,
            request=httpx.Request("POST", url),
        )

    monkeypatch.setattr(httpx, "post", fake_post)
    response = client.post("/detect", json=valid_detection_request_data)
    assert response.status_code == 200
    assert response.json() == valid_detection_response_data


@pytest.mark.parametrize(
    "exception, expected_status, expected_detail",
    [
        (httpx.ConnectError, 503, "Service unavailable"),
        (httpx.TimeoutException, 504, "Detector timeout"),
        (httpx.RequestError, 502, "Detector communication error"),
    ],
)
def test_detector_errors(
    exception,
    expected_status,
    expected_detail,
    monkeypatch,
    valid_detection_request_data,
):
    def fake_post(url, json, timeout):
        raise exception("Test error")

    monkeypatch.setattr(httpx, "post", fake_post)
    response = client.post("/detect", json=valid_detection_request_data)
    assert response.status_code == expected_status
    assert response.json()["detail"] == expected_detail


def test_detector_http_error(monkeypatch, valid_detection_request_data):
    def fake_post(url, json, timeout):
        return httpx.Response(
            status_code=500,
            json={"detail": "Internal server error"},
            request=httpx.Request("POST", url),
        )

    monkeypatch.setattr(httpx, "post", fake_post)
    response = client.post("/detect", json=valid_detection_request_data)
    assert response.status_code == 502
    assert response.json()["detail"] == "Detector returned an error"
