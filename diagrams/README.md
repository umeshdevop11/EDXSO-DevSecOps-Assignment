Create and export two PNGs here using draw.io:
1. `system-architecture.png`: Browser/client → edge/WAF boundary → Flask API → Redis queue → Celery worker → PostgreSQL; Prometheus scrapes API; Grafana reads Prometheus; GitHub Actions runs tests/scans.
2. `security-trust-boundaries.png`: public client, edge, API, private queue/worker, database, secrets/config, monitoring. Label assets, threats, controls, and evidence.
