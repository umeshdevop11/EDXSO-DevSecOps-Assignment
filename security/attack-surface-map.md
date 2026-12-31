\# EDXSO Application Attack Surface Map



\## 1. System Overview



The demonstration application uses a Flask API, PostgreSQL database, Redis message broker, Celery background worker, Prometheus monitoring and Grafana dashboards.



\## 2. Components and Trust Boundaries



| Component | Entry Point | Security Concern | Required Control |

|---|---|---|---|

| Client | HTTP requests | Malicious input | Input validation |

| Flask API | Port 8000 | Authentication and API abuse | Authentication, authorization, rate limits |

| PostgreSQL | Internal network | Unauthorized database access | Least privilege |

| Redis | Internal network | Unauthorized queue access | Network isolation and authentication |

| Celery worker | Redis queue | Malicious or invalid tasks | Task validation and restricted permissions |

| Prometheus | Port 9090 | Metrics exposure | Restrict access |

| Grafana | Port 3000 | Dashboard access | Strong credentials and access control |

| Docker host | Container runtime | Container compromise | Non-root containers and image scanning |



\## 3. Data Flow



1\. Client submits a generation request to the API.

2\. API validates the request and user identity.

3\. API records the job in PostgreSQL.

4\. API sends the task to Redis.

5\. Celery worker processes the task.

6\. Job status is updated in PostgreSQL.

7\. Client retrieves job status through the API.

8\. Prometheus collects application metrics.

9\. Grafana visualizes monitoring information.



\## 4. Trust Boundaries



\*\*Boundary A — External client to API\*\*



Risks: Unauthorized access, invalid input, excessive requests.



Controls: Authentication, input validation, authorization and rate limiting.



\*\*Boundary B — API to database\*\*



Risks: SQL injection, excessive privileges and unauthorized records access.



Controls: Parameterized queries, restricted database accounts and ownership checks.



\*\*Boundary C — API to Redis and Celery\*\*



Risks: Unauthorized task submission and queue abuse.



Controls: Private network, Redis access restrictions and task validation.



\*\*Boundary D — Monitoring services\*\*



Risks: Exposure of internal metrics and administrative dashboards.



Controls: Access restrictions and strong Grafana credentials.



\## 5. Important Security Assets



\- User identities and account information.

\- Credit balances and transaction records.

\- Job identifiers and generation status.

\- Database credentials.

\- Redis credentials.

\- API configuration.

\- Monitoring and operational logs.



\## 6. Security Testing Scope



Testing is limited to the local demonstration environment and project-owned containers.



Planned checks include:

\- Authentication and authorization validation.

\- Cross-user job access tests.

\- Dependency vulnerability scanning.

\- Secret detection.

\- Container image scanning.

\- API input validation.

\- Monitoring and alert verification.



\## 7. Assessment Limitations



The attack surface describes the implemented demonstration architecture. Controls marked as planned or pending must be verified before they are reported as effective.

