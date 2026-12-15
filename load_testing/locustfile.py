from typing import ClassVar

from locust import HttpUser, between, task


class AnomalyUser(HttpUser):
    wait_time = between(0.1, 0.5)
    data: ClassVar[dict] = {
        "metric_name": "cpu_usage",
        "start_time": "2026-12-08T12:00:00Z",
        "interval_seconds": 60,
        "values": [10, 11, 12, 13, 100],
    }

    @task
    def get_anomaly(self):
        self.client.post("/detect", json=self.data)
