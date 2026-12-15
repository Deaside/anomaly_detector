# Load Testing Report

## 1. Objective

The objective of load testing is to evaluate the performance, stability, and throughput of the Anomaly Detector REST API under increasing concurrent user load.

The following metrics were analyzed:

- Requests per second (RPS).
- Average response time.
- Response time percentiles (p50, p95, p99).
- Minimum and maximum response time.
- Number and percentage of failed requests.
- Service availability.

## 2. Test Environment

All experiments were conducted in a local environment.

| Component | Technology |
|---|---|
| Hardware | MacBook Air |
| Operating system | macOS |
| Containerization | Docker |
| Container orchestration | Docker Compose |
| Application framework | FastAPI |
| Load testing tool | Locust |
| Metrics collection | Prometheus |
| Metrics visualization | Grafana |

The application consists of two microservices: API and Detector. The API receives HTTP requests and forwards anomaly detection requests to the Detector service.

Both microservices were running in Docker containers during load testing.

## 3. Test Scenario

The load testing scenario simulates multiple concurrent users sending anomaly detection requests to the API.

- HTTP method: POST
- Endpoint: `/detect`
- Base URL: `http://localhost:8000`
- Wait time between tasks: 0.1–0.5 seconds
- Detection algorithm: Interquartile Range (IQR)

Each virtual user sends the same input data containing five observations and one anomaly.

The test scenario is implemented in [locustfile.py](./locustfile.py).

The following load configurations were selected:

| Test | Concurrent users | Spawn rate (users/s) | Planned duration |
|---|---:|---:|---:|
| Test 1 | 10 | 2 | 120 seconds |
| Test 2 | 50 | 10 | 120 seconds |
| Test 3 | 100 | 20 | 120 seconds |

The application configuration and request payload remained unchanged between experiments.

## 4. Reproduction Instructions

Start the application from the project root using Docker Compose:

`docker compose up -d --build`

Navigate to the load testing directory:

`cd load_testing`

Create and activate a Python virtual environment:

`python3 -m venv .venv`

`source .venv/bin/activate`

Install the required dependencies:

`python -m pip install -r requirements.txt`

Start Locust:

`locust --host http://localhost:8000`

Open the Locust web interface at http://localhost:8089 and configure the test parameters according to the table above.

The monitoring dashboard is available in Grafana at http://localhost:3000.

## 5. Test Results

| Metric | 10 users | 50 users | 100 users |
|---|---:|---:|---:|
| Total requests | 3665 | 3874 | 3817 |
| Failed requests | 0 | 0 | 0 |
| Failure rate | 0% | 0% | 0% |
| Current RPS | 32.0 | 31.9 | 30.4 |
| Average response time (ms) | 20.70 | 1215.94 | 2751.45 |
| Median response time (ms) | 16 | 1200 | 2700 |
| p95 response time (ms) | 43 | 1700 | 3700 |
| p99 response time (ms) | 82 | 1800 | 3900 |
| Minimum response time (ms) | 10 | 11 | 12 |
| Maximum response time (ms) | 217 | 2074 | 4205 |

Across all three experiments, a total of 11,356 requests were completed without any failures registered by Locust.

### Test 1 — 10 users

The application demonstrated low response times and stable throughput of approximately 32 requests per second. No request failures were registered.

### Test 2 — 50 users

Increasing the number of concurrent users by a factor of five did not significantly improve throughput. However, the average response time increased to approximately 1.22 seconds.

This behavior indicates potential system saturation.

### Test 3 — 100 users

The average response time increased further to approximately 2.75 seconds, while the observed current throughput decreased slightly to 30.4 requests per second.

No request failures were registered, but application responsiveness degraded significantly.

## 6. Monitoring

Prometheus and Grafana were used to observe application behavior during load testing.

The Grafana dashboard provides the following metrics for both microservices:

- Requests per second.
- Average response time.
- HTTP errors per second.
- Service availability.

Monitoring data was used alongside Locust statistics to observe throughput and latency under increasing load.

## 7. Test Artifacts

Detailed test results are stored in the following directories:

- [10 concurrent users](./results/10_users/)
- [50 concurrent users](./results/50_users/)
- [100 concurrent users](./results/100_users/)

Each directory contains exported Locust results and monitoring evidence.

## 8. Identified Limitations

The application demonstrated signs of saturation at approximately 30–32 requests per second in the current test environment.

Increasing the number of concurrent users from 10 to 100 resulted in:

- An approximately 133-fold increase in average response time.
- A 5% decrease in observed current throughput.
- No increase in the registered failure rate.

Potential performance bottlenecks include:

- Synchronous HTTP communication between microservices.
- Creation of new HTTPX clients for individual requests.
- Limited thread pool capacity.
- Local CPU and Docker resource constraints.

These are potential explanations rather than confirmed root causes. Additional profiling is required to identify the actual performance bottleneck.

The results are specific to the local test environment and the selected request payload. They do not establish the maximum throughput of the application in other environments.

## 9. Potential Improvements

The following improvements could be investigated in future work:

- Reusing an HTTPX client and its connection pool.
- Introducing asynchronous communication between microservices.
- Profiling CPU usage and request processing.
- Evaluating different Uvicorn worker configurations.
- Performing additional load tests with larger input datasets.

## 10. Conclusion

The load testing objective was achieved. The application was evaluated under three different levels of concurrent user load using Locust.

All recorded requests completed without registered failures. However, increasing concurrency revealed a significant increase in response time without a corresponding increase in throughput.

Prometheus and Grafana provided application-level monitoring during the experiments.

The collected results demonstrate the importance of load testing and monitoring for identifying performance limitations in a microservice-based application.