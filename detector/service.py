from datetime import timedelta

from algorithms import detect_iqr
from metrics import anomalies_detected_total
from schemas import Anomaly, DetectionRequest, DetectionResponse


def detect_anomalies(request: DetectionRequest) -> DetectionResponse:
    anomalies_indices: list[int] = detect_iqr(request.values)
    detected_anomalies: list[Anomaly] = []
    for index_anomaly in anomalies_indices:
        new_time = request.start_time + timedelta(
            seconds=request.interval_seconds * (index_anomaly)
        )
        anomaly = Anomaly(
            index=index_anomaly, timestamp=new_time, value=request.values[index_anomaly]
        )
        detected_anomalies.append(anomaly)
    answer = DetectionResponse(
        metric_name=request.metric_name,
        algorithm="iqr",
        total_count=len(request.values),
        anomaly_count=len(detected_anomalies),
        anomalies=detected_anomalies,
    )
    anomalies_detected_total.inc(answer.anomaly_count)
    return answer
