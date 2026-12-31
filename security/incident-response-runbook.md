# Incident response runbook
1. Triage the alert, affected service, time window, and severity.
2. Contain by disabling the affected endpoint or rolling back a bad release when safe.
3. Preserve logs, request/job IDs, deployment commit, and alert timestamps.
4. Remediate the root cause; rotate exposed credentials if applicable.
5. Recover through CI, run smoke tests, and monitor service health.
6. Communicate verified facts to the responsible team and affected users.
7. Write a blameless postmortem and track corrective actions.
