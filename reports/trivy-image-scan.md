# Trivy Image Scan

Status: SAMPLE PLACEHOLDER — NOT AN ACTUAL SCAN RESULT.

Target image: edxso-api:local

Actual scan command:
docker run --rm -v "${PWD}:/project" aquasec/trivy:latest image --format json --output /project/reports/trivy-image-report.json edxso-api:local

Actual result: Pending execution and verification.
