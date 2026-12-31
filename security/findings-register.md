\# EDXSO Security Findings Register



\*\*Project:\*\* EDXSO DevSecOps Assignment  

\*\*Assessment type:\*\* Application and infrastructure security review  

\*\*Environment:\*\* Local Docker demonstration environment



\## 1. Findings Summary



| ID | Security Area | Risk | Status |

|---|---|---|---|

| SEC-001 | Authentication | High | Remediation required |

| SEC-002 | Authorization | High | Testing required |

| SEC-003 | Secrets management | Medium | Gitleaks scan passed |

| SEC-004 | Dependency security | Medium | pip-audit passed |

| SEC-005 | Container security | Medium | Trivy verification pending |

| SEC-006 | API rate limiting | Medium | Testing required |

| SEC-007 | Database permissions | High | Testing required |

| SEC-008 | Logging and monitoring | Medium | Partially implemented |



\## 2. Detailed Findings



\### SEC-001: Demo Authentication Mechanism



\*\*Asset:\*\* Backend API  

\*\*Severity:\*\* High  

\*\*Observation:\*\* The demonstration API uses the `X-User-ID` request header to identify users.



\*\*Risk:\*\* A caller may be able to claim another user's identity if this header is trusted without authentication.



\*\*Recommended remediation:\*\*

\- Implement JWT or another secure authentication mechanism.

\- Validate user identity on the server.

\- Never trust client-supplied user IDs as proof of identity.

\- Add authentication tests.



\*\*Retest:\*\* Pending.



\### SEC-002: Cross-User Authorization



\*\*Asset:\*\* Job status API  

\*\*Severity:\*\* High  

\*\*Observation:\*\* Job ownership must be checked for every job-status request.



\*\*Risk:\*\* Users could potentially access another user's job information if ownership checks are missing.



\*\*Recommended remediation:\*\*

\- Check authenticated user identity against job ownership.

\- Return 403 or an appropriate non-disclosing 404 for unauthorized access.

\- Add cross-user authorization tests.



\*\*Retest:\*\* Pending.



\### SEC-003: Secret Exposure



\*\*Asset:\*\* Project source files  

\*\*Severity:\*\* Medium  

\*\*Evidence:\*\* Gitleaks local scan reported no leaks.



\*\*Recommended remediation:\*\*

\- Keep `.env` excluded from Git.

\- Store production credentials in a secret manager.

\- Rotate any credentials if exposure is discovered.



\*\*Status:\*\* Scan passed; manual configuration review still required.



\### SEC-004: Vulnerable Dependencies



\*\*Asset:\*\* Python backend dependencies  

\*\*Severity:\*\* Medium  

\*\*Evidence:\*\* pip-audit reported no known vulnerabilities after dependency upgrades.



\*\*Remediation:\*\* Updated Flask and pytest versions.



\*\*Retest:\*\* Passed according to the latest pip-audit output.



\### SEC-005: Container Security



\*\*Asset:\*\* Docker API image  

\*\*Severity:\*\* Medium  

\*\*Observation:\*\* Container vulnerabilities and configuration weaknesses require verification.



\*\*Recommended remediation:\*\*

\- Use minimal base images.

\- Run containers as non-root.

\- Scan images using Trivy.

\- Rebuild images after dependency updates.



\*\*Retest:\*\* Pending Trivy results.



\### SEC-006: API Abuse and Rate Limiting



\*\*Asset:\*\* Generate API endpoint  

\*\*Severity:\*\* Medium  

\*\*Observation:\*\* Rate-limiting controls require verification.



\*\*Recommended remediation:\*\*

\- Apply per-user and per-IP request limits.

\- Validate request payloads.

\- Monitor repeated failures and unusual request rates.

\- Add abuse alerts.



\*\*Retest:\*\* Pending.



\### SEC-007: Database Access Controls



\*\*Asset:\*\* PostgreSQL database  

\*\*Severity:\*\* High  

\*\*Observation:\*\* Database user privileges and job ownership enforcement require verification.



\*\*Recommended remediation:\*\*

\- Use least-privilege database accounts.

\- Restrict database network exposure.

\- Enforce ownership checks in application queries.

\- Avoid exposing database credentials.



\*\*Retest:\*\* Pending.



\### SEC-008: Logging and Monitoring



\*\*Asset:\*\* API, Celery worker and Prometheus  

\*\*Severity:\*\* Medium  

\*\*Observation:\*\* Structured JSON logging and monitoring metrics have been implemented.



\*\*Recommended remediation:\*\*

\- Include request IDs and job IDs.

\- Avoid logging secrets or sensitive user data.

\- Configure actionable alerts.

\- Verify alerts through controlled tests.



\*\*Retest:\*\* Pending.



\## 3. Assessment Limitations



This register documents identified design risks and controls requiring verification. Items marked pending must not be considered tested, fixed or passed without supporting evidence.



Testing is limited to the local demonstration environment and authorized project assets. No production or third-party systems were tested.

