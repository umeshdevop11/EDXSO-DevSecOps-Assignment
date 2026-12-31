# Trivy Filesystem Scan

Status: SAMPLE PLACEHOLDER — NOT AN ACTUAL SCAN RESULT.

Purpose: Record vulnerabilities, misconfigurations and exposed secrets discovered by Trivy.

Actual scan command:
docker run --rm -v "${PWD}:/project" aquasec/trivy:latest fs --scanners vuln,misconfig,secret --format json --output /project/reports/trivy-fs-report.json /project

Actual result: Pending execution and verification.
