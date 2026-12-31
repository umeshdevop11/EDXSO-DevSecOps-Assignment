\# Incident Postmortem: Video Generation Failure



\*\*Incident ID:\*\* EDXSO-INC-001  

\*\*Severity:\*\* SEV-1  

\*\*Status:\*\* Resolved — corrective actions tracked  

\*\*Incident Type:\*\* Frontend/API configuration failure



\## 1. Executive Summary



A production frontend deployment introduced an incorrect API base URL pointing to `http://localhost:8000/api`. Users could access the application and sign up, but video generation requests failed because the browser attempted to connect to its own localhost instead of the deployed API.



Credits were deducted for failed generation requests and were not automatically refunded. The incident was resolved by restoring the previous frontend version.



\## 2. Business and User Impact



\- Users were unable to generate videos.

\- Signup functionality continued working.

\- 312 video-generation requests failed.

\- Credits were deducted without successful generation.

\- Users experienced service disruption and reduced trust.

\- The incident affected the generation workflow, not the entire application.



\## 3. Incident Timeline



| Time | Event |

|---|---|

| Friday 10:05 | New frontend manually deployed. |

| 10:20 | Video-generation failures began. |

| 12:40 | First customer complaint received. |

| 13:30 | Developer identified incorrect localhost API configuration. |

| 14:10 | Previous frontend version restored. |



\## 4. Root Cause



The frontend production configuration contained:



`http://localhost:8000/api`



The browser interpreted localhost as the user's own device rather than the production API server.



The manual deployment process did not validate the production API URL before release.



\## 5. Contributing Factors



1\. No automated production configuration validation.

2\. No deployment approval or automated release gate.

3\. No synthetic end-to-end generation check.

4\. Monitoring did not alert promptly on frontend/API connectivity failures.

5\. Credit reconciliation did not automatically refund failed generations.



\## 6. Detection and Response Gaps



The issue was initially detected through a customer complaint rather than automated monitoring.



Monitoring focused on backend availability and did not sufficiently validate the complete frontend-to-API journey.



\## 7. Recovery and Customer Remediation



The previous frontend version was restored.



The engineering team should identify affected generation records, reconcile job status with successful output, calculate incorrectly deducted credits and refund affected users.



Refund completion must be verified against transaction records before marking remediation complete.



\## 8. Corrective and Preventive Actions



| Action | Owner | Priority |

|---|---|---|

| Validate production API URL during builds | Frontend Engineer | P0 |

| Add automated frontend/API smoke tests | QA Engineer | P0 |

| Add deployment approval and rollback controls | DevOps Engineer | P1 |

| Configure frontend/API incident alerts | SRE Engineer | P1 |

| Implement idempotent credit reconciliation | Backend Engineer | P0 |

| Add deployment health verification | DevOps Engineer | P1 |

| Document rollback procedures | Engineering Lead | P2 |



\*\*Status:\*\* Proposed actions. Completion requires implementation and retesting evidence.



\## 9. Lessons Learned



\- Production configuration must be validated before deployment.

\- Monitoring should verify user-facing functionality, not only server health.

\- Credit transactions must be tied to successful job completion.

\- Automated deployment and rollback controls reduce recovery time.

\- Customer impact should be measured and communicated promptly.



\## 10. Blameless Conclusion



This incident resulted from gaps in deployment validation, monitoring and transaction reconciliation. The purpose of this review is to improve systems and processes rather than assign individual blame. Preventive controls and measurable follow-up actions will reduce the likelihood and impact of similar incidents.

