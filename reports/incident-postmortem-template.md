# Incident postmortem — fictional video-generation failure

## Summary
The supplied scenario describes a frontend deployment containing `http://localhost:8000/api` as its production API URL. Browser requests therefore targeted each customer's own device instead of the production API.

## Impact
The assignment states 312 generations failed and credits had not yet been refunded. Do not invent further impact numbers.

## Timeline (IST)
- 10:05 — New frontend version manually deployed.
- 10:20 — Generate Video fails while credits are deducted.
- 12:40 — First customer complaint arrives by WhatsApp.
- 13:30 — Developer finds the localhost API URL.
- 14:10 — Old version restored manually; 312 failed generations remain to reconcile.

## Root cause
A development-only API endpoint was included in the production frontend build. Deployment validation did not catch it.

## Detection gap
No automated post-deployment generation smoke test or sufficiently sensitive failure alert detected the issue promptly.

## Corrective actions
| Priority | Action | Owner | Status |
|---|---|---|---|
| P0 | Reject localhost URLs in production build | Frontend owner | Proposed |
| P0 | Identify failed jobs and refund eligible credits idempotently | Backend + Support | Proposed |
| P1 | Add post-deployment generate/status smoke test | DevOps | Proposed |
| P1 | Alert on generation failures and API 5xx rate | SRE | Proposed |
| P1 | Require reviewed CI/CD deployment and rollback plan | Engineering lead | Proposed |
| P2 | Add staging verification checklist | QA | Proposed |

## Credit reconciliation
Query jobs in the incident window, identify affected user IDs, verify charge status, refund each eligible credit exactly once using an idempotent transaction, record refund references, reconcile totals, and notify affected users.

## Prevention
Use environment-specific configuration, fail production builds containing localhost endpoints, run post-deployment smoke tests, monitor generation success/error rates, and maintain a tested rollback procedure.

## Lessons
Keep the review blameless and focus on improving systems and processes.
