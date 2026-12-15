from prometheus_client import Counter

anomalies_detected_total = Counter(
    "anomalies_detected_total", "Total number of detected anomalies"
)
