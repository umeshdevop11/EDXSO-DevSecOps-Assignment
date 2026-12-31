# EDXSO DevSecOps Assignment 1 — Starter Project

This is a local demonstration starter for the seven assignment tasks. It includes a Flask API, Redis/Celery queue, PostgreSQL credit/job records, Prometheus/Grafana monitoring, k6 load test, security templates, and GitHub Actions.

**Important:** run and verify everything yourself. Complete the reports with actual results and screenshots. Do not claim a test or alert worked unless you observed it.

## Requirements
- Docker Desktop + WSL2 integration (Windows), or Docker Engine + Compose plugin (Linux)
- Git
- Optional: k6 installed locally

## Start (WSL/Linux)
```bash
cp .env.example .env
# Edit .env and replace all CHANGE_ME values
docker compose up --build -d
docker compose ps
curl http://localhost:8000/health
```

## Start (Windows PowerShell)
```powershell
Copy-Item .env.example .env
# Edit .env and replace all CHANGE_ME values
docker compose up --build -d
docker compose ps
Invoke-RestMethod http://localhost:8000/health
```

## Create and check a job
```bash
curl -X POST http://localhost:8000/api/generate -H "Content-Type: application/json" -H "X-User-ID: demo-user" -d '{"duration_seconds":30}'
curl http://localhost:8000/api/jobs/PASTE_JOB_ID_HERE -H "X-User-ID: demo-user"
```
A job takes at least 30 seconds. Check status again until it becomes `completed`.

## Web interfaces
- API: http://localhost:8000
- Prometheus: http://localhost:9090
- Grafana: http://localhost:3000 (username `admin`; password is `GRAFANA_PASSWORD` in `.env`)

## Run tests
```bash
docker compose exec api pytest -q
```

## Load test
Install k6, then run:
```bash
k6 run tests/load-test.js
```
It uses 50 virtual users. Save the real terminal output in your evidence folder and fill `reports/test-results-template.md`.

## Security scans
```bash
pip-audit -r backend/requirements.txt
gitleaks detect --source . --no-git
trivy fs .
trivy image edxso-api:local
```

## Important limitations
- `X-User-ID` is a demo identity header, not production authentication. Replace it with verified JWT/session authentication before real use.
- Job generation is simulated; no real video is created.
- The sample credit workflow is illustrative. For production, implement durable idempotency keys, transactional outbox/queue publishing, database migrations, reconciliation, and tested concurrent credit updates.
- Prometheus alert rules are included, but notification delivery needs Alertmanager configuration.
- Cloudflare/WAF is not deployed locally; see `security/edge-controls.md`.
- The starter has not been independently executed in your environment. Validate and fix any environment-specific issues.

## Evidence checklist
Capture real screenshots/results for: running containers, API job creation/status, Grafana dashboard, an alert firing, k6 output, security scan output, two fixed findings with retest evidence, and two diagrams.

## AI disclosure
Disclose any AI assistance used, what it helped create, and what you independently reviewed and tested.
