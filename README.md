# Anomaly Detector

A microservice-based REST application for detecting anomalies in numerical time series.

The project was developed as a final assignment for the DevOps course. Its primary objective is to demonstrate an automated software development lifecycle, including testing, static analysis, containerization, CI/CD, artifact publishing, monitoring, and load testing.

## Architecture

The application consists of two independent microservices:

- **API** — receives HTTP requests, validates input data, communicates with the Detector service, and returns detection results.
- **Detector** — detects anomalies using the Interquartile Range (IQR) algorithm.

Prometheus collects metrics from both microservices, while Grafana provides monitoring dashboards.

```text
Client
  |
  v
API :8000
  |
  v
Detector :8001

API + Detector
  |
  | Metrics collection
  v
Prometheus :9090
  |
  v
Grafana :3000
```

The application is stateless and does not require a database.

## Technology Stack

| Component | Technology |
|---|---|
| Programming language | Python 3.13.5 |
| REST API | FastAPI |
| Data validation | Pydantic |
| HTTP communication | HTTPX |
| Anomaly detection | NumPy, IQR |
| Automated testing | Pytest |
| Static analysis | Ruff |
| Containerization | Docker |
| Service management | Docker Compose |
| CI/CD | GitHub Actions |
| Container registry | GitHub Container Registry |
| Metrics collection | Prometheus |
| Monitoring | Grafana |
| Load testing | Locust |

## Getting Started

### Prerequisites

- Git
- Docker
- Docker Compose v2

Python is not required on the host machine to run the application using Docker Compose.

### Installation and Startup

Clone the repository:

```bash
git clone https://github.com/Deaside/anomaly_detector.git
cd anomaly_detector
```

Build and start all services:

```bash
docker compose up -d --build
```

Check the service status:

```bash
docker compose ps
```

### Available Services

| Service | Address |
|---|---|
| REST API | http://localhost:8000 |
| Swagger UI | http://localhost:8000/docs |
| Prometheus | http://localhost:9090 |
| Grafana | http://localhost:3000 |

The Detector service is available only within the internal Docker network.

To stop the application:

```bash
docker compose down
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Check API availability |
| POST | `/detect` | Detect anomalies in a time series |
| GET | `/metrics` | Expose Prometheus metrics |

### Health Check

```bash
curl http://localhost:8000/health
```

Expected response:

```json
{
  "status": "ok",
  "service": "api"
}
```

### Anomaly Detection

```bash
curl -X POST http://localhost:8000/detect \
  -H "Content-Type: application/json" \
  -d '{
    "metric_name": "cpu_usage",
    "start_time": "2026-12-08T12:00:00Z",
    "interval_seconds": 60,
    "values": [10, 11, 12, 13, 100]
  }'
```

Expected response:

```json
{
  "metric_name": "cpu_usage",
  "algorithm": "iqr",
  "total_count": 5,
  "anomaly_count": 1,
  "anomalies": [
    {
      "index": 4,
      "timestamp": "2026-12-08T12:04:00Z",
      "value": 100.0
    }
  ]
}
```

### Input Requirements

- The metric name must not be empty.
- The start time must include timezone information.
- The observation interval must be positive.
- The input must contain between 5 and 100 observations.
- All observations must be finite numerical values.

### Error Handling

| HTTP status | Description |
|---|---|
| 422 | Invalid input data |
| 502 | Detector communication or upstream response error |
| 503 | Detector service unavailable |
| 504 | Detector request timeout |

## Anomaly Detection Algorithm

The Detector uses the Interquartile Range method.

The algorithm calculates the first and third quartiles of the input data and identifies observations outside the following boundaries:

- Lower boundary: Q1 − 1.5 × IQR
- Upper boundary: Q3 + 1.5 × IQR
- IQR = Q3 − Q1

The response contains the indices, timestamps, and values of detected anomalies.

## Configuration

Application configuration is provided through environment variables.

| Variable | Description | Docker Compose value |
|---|---|---|
| DETECTOR_URL | Internal Detector service address | http://detector:8001 |

No application credentials or registry tokens are required for local startup.

The monitoring interfaces are intended for local development and testing, not public deployment.

## Automated Testing

The project includes 43 automated tests covering:

- Anomaly detection logic.
- Request and response validation.
- Detector service logic.
- REST API endpoints.
- Communication between microservices.
- Error handling.

Python 3.13.5 is recommended for running tests locally.

Run API tests from the project root:

```bash
cd api
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements_dev.txt
python -m pytest -v
deactivate
cd ..
```

Run Detector tests:

```bash
cd detector
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements_dev.txt
python -m pytest -v
deactivate
cd ..
```

## Static Analysis

Ruff is used for static code analysis and formatting checks.

From the project root, after installing the API development dependencies:

```bash
source api/.venv/bin/activate
ruff check .
ruff format --check .
```

Both checks are included in the CI pipeline.

## CI/CD Pipeline

GitHub Actions automatically runs the CI pipeline on pushes and pull requests targeting the main branch.

The pipeline consists of four jobs:

1. API tests.
2. Detector tests.
3. Static analysis and formatting checks.
4. Docker image building and integration testing.

The integration tests verify application availability and anomaly detection through real HTTP requests.

Docker images are published to GitHub Container Registry after successful checks on the main branch.

- [CI workflow](.github/workflows/ci.yaml)
- [GitHub Actions](https://github.com/Deaside/anomaly_detector/actions)

## Docker Images and Versioning

The application uses separate Docker images for the API and Detector services.

Published images are tagged with the corresponding Git commit SHA, ensuring traceability between source code and build artifacts.

- [API container package](https://github.com/Deaside/anomaly_detector/pkgs/container/anomaly-api)
- [Detector container package](https://github.com/Deaside/anomaly_detector/pkgs/container/anomaly-detector)

Select a successfully published commit SHA from the available package versions.

Download the corresponding images:

```bash
docker pull ghcr.io/deaside/anomaly-api:<commit-sha>
docker pull ghcr.io/deaside/anomaly-detector:<commit-sha>
```

Replace `<commit-sha>` with the actual image tag.

## Monitoring

### Prometheus

Prometheus collects metrics from both microservices every five seconds.

Open the targets page to verify metrics collection:

http://localhost:9090/targets

Both application targets should have the UP status.

The Prometheus configuration is available in [monitoring/prometheus.yml](monitoring/prometheus.yml).

### Grafana

Open Grafana at http://localhost:3000.

On a fresh installation, the default credentials are:

- Username: admin
- Password: admin

Change the default password when prompted.

The Prometheus data source and the Anomaly Detector Monitoring dashboard are automatically configured through Grafana Provisioning.

The dashboard contains four main panels:

- Requests per second.
- Average response time.
- HTTP errors per second.
- Service availability.

Service availability indicates whether Prometheus can successfully scrape the corresponding service.

Dashboard definitions and provisioning configurations are stored in [monitoring/grafana](monitoring/grafana/).

To verify monitoring, send several requests to the detection endpoint and observe the dashboard.

To demonstrate service failure and recovery:

```bash
docker compose stop detector
```

The Detector target should become unavailable.

Restore the service:

```bash
docker compose start detector
```

The target should return to the UP state.

## Load Testing

Locust is used to evaluate application performance under concurrent user load.

Three load tests were conducted with 10, 50, and 100 concurrent virtual users.

| Concurrent users | Requests | Current RPS | Average latency | Failure rate |
|---:|---:|---:|---:|---:|
| 10 | 3665 | 32.0 | 20.7 ms | 0% |
| 50 | 3874 | 31.9 | 1215.94 ms | 0% |
| 100 | 3817 | 30.4 | 2751.45 ms | 0% |

A total of 11,356 requests were recorded without registered failures.

The application demonstrated signs of saturation at approximately 30–32 requests per second in the local test environment.

Detailed results and reproduction instructions are available in the [Load Testing Report](load_testing/REPORT.md).

## Project Structure

```text
anomaly_detector/
├── .github/
│   └── workflows/
├── api/
│   ├── tests/
│   ├── Dockerfile
│   ├── main.py
│   └── requirements.txt
├── detector/
│   ├── tests/
│   ├── Dockerfile
│   ├── algorithms.py
│   ├── main.py
│   ├── metrics.py
│   ├── service.py
│   └── requirements.txt
├── monitoring/
│   ├── prometheus.yml
│   └── grafana/
│       ├── dashboards/
│       └── provisioning/
├── load_testing/
│   ├── locustfile.py
│   ├── requirements.txt
│   ├── results/
│   └── REPORT.md
├── compose.yaml
├── .gitignore
├── README.md
└── REPORT.md
```

## Known Limitations

- The application currently supports only the IQR anomaly detection algorithm.
- Input data is limited to 100 observations per request.
- Increased concurrency leads to significant response time degradation.
- The exact performance bottleneck requires additional profiling.
- The infrastructure is designed for local deployment rather than production use.

## Troubleshooting

| Problem | Possible solution |
|---|---|
| Port already in use | Stop the conflicting application or change the published port |
| Detector unavailable | Check its container status and logs |
| Grafana shows no data | Verify Prometheus targets and send requests to the API |
| Dashboard missing | Verify dashboard JSON and provisioning configuration |
| Code formatting check fails | Run Ruff locally and commit the corrections |

View application logs:

```bash
docker compose logs
```

## Project Report

Evidence of compliance with the final DevOps project requirements is available in [REPORT.md](REPORT.md).