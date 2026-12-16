# DevOps Final Project Report

## Project: Anomaly Detector

This report provides evidence of compliance with the mandatory requirements of the DevOps final project.

## 1. Public Git Repository

The application source code, infrastructure configuration, automated tests, monitoring configuration, and load testing results are stored in a public GitHub repository.

Evidence:

- [GitHub repository](https://github.com/Deaside/anomaly_detector)
- [Commit history](https://github.com/Deaside/anomaly_detector/commits/main/)
- [Pull Requests](https://github.com/Deaside/anomaly_detector/pulls?q=is%3Apr+is%3Aclosed)

## 2. Secrets Management

Sensitive information must not be stored in the repository.

The project uses `.gitignore` to exclude local environment files, virtual environments, caches, and other unnecessary files.

GitHub Actions uses the automatically provided `GITHUB_TOKEN` to authenticate with GitHub Container Registry. Registry credentials are not hardcoded in the CI configuration.

Evidence:

- [.gitignore](.gitignore)
- [CI configuration](.github/workflows/ci.yaml)
- [GitHub Secrets screenshot](docs/evidence/github-secrets.png)

## 3. Project Documentation

The README contains an application description, architecture overview, technology stack, installation instructions, API examples, testing instructions, monitoring configuration, and troubleshooting recommendations.

Evidence:

- [README.md](README.md)
- [Installation and startup instructions](README.md#installation-and-startup)

## 4. REST API Endpoints

The application provides the following HTTP endpoints:

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/health` | Health check |
| POST | `/detect` | Anomaly detection |
| GET | `/metrics` | Prometheus metrics |

The API validates incoming requests and communicates with the Detector microservice.

Evidence:

- [API implementation](api/main.py)
- [Detector implementation](detector/main.py)
- [HTTP request examples and expected responses](README.md#api-endpoints)
- [Successful integration tests](https://github.com/Deaside/anomaly_detector/actions/runs/49588167915/job/152698182911)

## 5. Continuous Integration

GitHub Actions automatically runs the CI pipeline on pushes and pull requests targeting the main branch.

The pipeline consists of four jobs:

1. API tests.
2. Detector tests.
3. Static analysis and formatting checks.
4. Docker image building and integration testing.

The application includes 43 automated tests covering business logic, input validation, HTTP endpoints, and error handling.

An intentional test failure was introduced by changing the expected health check status code from 200 to 201. This demonstrated that a failing test causes the CI pipeline to fail. The incorrect assertion was subsequently restored.

Evidence:

- [CI workflow](.github/workflows/ci.yaml)
- [Successful CI run](https://github.com/Deaside/anomaly_detector/actions/runs/49588167915)
- [API test results](https://github.com/Deaside/anomaly_detector/actions/runs/49588167915/job/152697785166)
- [Detector test results](https://github.com/Deaside/anomaly_detector/actions/runs/49588167915/job/152697784355)
- [Intentional test failure](https://github.com/Deaside/anomaly_detector/actions/runs/48777365561)
- [Commit introducing the failing test](https://github.com/Deaside/anomaly_detector/commit/0594220207ad99a80d4f9e796578612376a8261a)

## 6. Static Code Analysis

Ruff is used for static code analysis and formatting verification.

The following commands are automatically executed in CI:

```bash
ruff check .
ruff format --check .
```

Detected linting and formatting issues were corrected.

Evidence:
- [Ruff configuration](ruff.toml)
- [Ruff checks in the CI workflow](.github/workflows/ci.yaml)
- [Successful static analysis job](https://github.com/Deaside/anomaly_detector/actions/runs/49588167915/job/152697785232)
- [CI pipeline Pull Request](https://github.com/Deaside/anomaly_detector/pull/1)

## 7. Docker Containerization

Both application microservices have individual Dockerfiles.

Docker Compose manages four services:

- API
- Detector
- Prometheus
- Grafana

The application can be built and started using a single command:

```bash
docker compose up -d --build
```

Health checks are configured for both application microservices.

Evidence:

- [API Dockerfile](api/Dockerfile)
- [Detector Dockerfile](detector/Dockerfile)
- [Docker Compose configuration](compose.yaml)
- [Startup instructions](README.md#installation-and-startup)
- [Successful Docker build and integration checks](https://github.com/Deaside/anomaly_detector/actions/runs/49588167915/job/152698182911)

## 8. Artifact Versioning and Publishing

Docker images are automatically published to GitHub Container Registry after successful checks on the main branch.

Each published image is tagged with the corresponding Git commit SHA, providing traceability between source code and build artifacts.

A successfully published version corresponds to commit:

`da4eb1c100b4334e0dace0fe6e86aab42a409325`

The images can be downloaded using:

```bash
docker pull ghcr.io/deaside/anomaly-api:da4eb1c100b4334e0dace0fe6e86aab42a409325

docker pull ghcr.io/deaside/anomaly-detector:da4eb1c100b4334e0dace0fe6e86aab42a409325
```

Evidence:

- [Successful image build and publication](https://github.com/Deaside/anomaly_detector/actions/runs/49588167915/job/152698182911)
- [Corresponding source code commit](https://github.com/Deaside/anomaly_detector/commit/da4eb1c100b4334e0dace0fe6e86aab42a409325)
- [Published container packages](https://github.com/Deaside?tab=packages)

## 9. Monitoring

Prometheus collects metrics from both microservices every five seconds.

Grafana provides a monitoring dashboard containing four main panels:

- Requests per second.
- Average response time.
- HTTP errors per second.
- Service availability.

Grafana Provisioning automatically configures the Prometheus data source and imports the dashboard when Grafana starts.

The monitoring configuration was tested using a clean Grafana storage volume. Service availability was also checked by stopping and restarting the Detector container.

Evidence:

- [Prometheus configuration](monitoring/prometheus.yml)
- [Grafana provisioning](monitoring/grafana/provisioning/)
- [Dashboard JSON](monitoring/grafana/dashboards/anomaly_detector.json)
- [Monitoring Pull Request](https://github.com/Deaside/anomaly_detector/pull/2)
- [Monitoring instructions](README.md#monitoring)

### Grafana Dashboard

![Grafana monitoring dashboard](load_testing/results/10_users/grafana.png)

## 10. Load Testing

Locust was used to evaluate the application under increasing concurrent user load.

Three experiments were conducted with 10, 50, and 100 virtual users.

| Metric | 10 users | 50 users | 100 users |
|---|---:|---:|---:|
| Total requests | 3665 | 3874 | 3817 |
| Failed requests | 0 | 0 | 0 |
| Failure rate | 0% | 0% | 0% |
| Current RPS | 32.0 | 31.9 | 30.4 |
| Average response time (ms) | 20.70 | 1215.94 | 2751.45 |
| p95 response time (ms) | 43 | 1700 | 3700 |
| p99 response time (ms) | 82 | 1800 | 3900 |

A total of 11,356 requests were recorded without registered failures.

The application demonstrated signs of saturation at approximately 30–32 requests per second in the local test environment. Increasing concurrency resulted in a significant increase in response time without a corresponding increase in throughput.

Evidence:

- [Locust test scenario](load_testing/locustfile.py)
- [Load testing dependencies](load_testing/requirements.txt)
- [Detailed Load Testing Report](load_testing/REPORT.md)
- [Results — 10 users](load_testing/results/10_users/)
- [Results — 50 users](load_testing/results/50_users/)
- [Results — 100 users](load_testing/results/100_users/)
- [Load testing Pull Request](https://github.com/Deaside/anomaly_detector/pull/3)

## Additional Implemented Features

In addition to the basic project requirements, the following features were implemented:

- Microservice architecture.
- Automated container image publication.
- Integration testing using real HTTP requests.
- Automatic Grafana provisioning.
- A custom Prometheus counter for detected anomalies.
- Service failure and recovery testing.

## Known Limitations

The main identified limitation is increased response latency under high concurrent load.

Potential bottlenecks include synchronous interservice communication, repeated HTTP client creation, thread pool limitations, and local resource constraints. Additional profiling is required to identify the actual root cause.

The application is intended for local deployment and educational purposes.

## DevOps Lifecycle Demonstration

The implemented development lifecycle follows this sequence:

1. Create a feature branch.
2. Implement and commit changes.
3. Push changes and create a Pull Request.
4. Run automated tests and static analysis.
5. Build Docker images and execute integration checks.
6. Merge verified changes into the main branch.
7. Automatically publish versioned Docker images.
8. Start the application using Docker Compose.
9. Observe application metrics in Prometheus and Grafana.

## Conclusion

The project demonstrates the main stages of an automated DevOps lifecycle, including source code management, continuous integration, automated testing, static analysis, containerization, artifact publishing, monitoring, and load testing.

The implementation and supporting evidence are available in the GitHub repository.