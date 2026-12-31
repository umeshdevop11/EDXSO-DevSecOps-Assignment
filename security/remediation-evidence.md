# Security Remediation Evidence

Status: EVIDENCE PENDING.

|Finding|Proposed remediation|Verification|
|-|-|-|
|Demo identity header|Replace with authenticated identity|Pending|
|Cross-user job access|Enforce ownership checks|Pending|
|Missing rate limiting|Add API rate limits|Pending|
|Database permissions|Apply least-privilege permissions|Pending|
|Container vulnerabilities|Scan and update affected packages|Pending|

Attach genuine before-and-after evidence when each fix is implemented and retested.



\### Setuptools vulnerability investigation



\*\*Finding:\*\* Trivy reported CVE-2025-47273 against setuptools 70.3.0.



\*\*Remediation performed:\*\*

\- Upgraded setuptools in the Docker image to version 84.2.1.

\- Rebuilt the API and worker images without cache.

\- Verified the runtime version using Python.

\- Verified installed package metadata using importlib.metadata.

\- Inspected the container filesystem and confirmed only setuptools-84.2.1.dist-info exists.



\*\*Scanner investigation:\*\*

\- Trivy JSON output contains a setuptools 70.3.0 package record without a FilePath.

\- The same report identifies setuptools 84.2.1 at its actual METADATA file.

\- The container filesystem contains only setuptools 84.2.1.



\*\*Conclusion:\*\* The old-version finding is a suspected SBOM/package-detection inconsistency. It remains under investigation and is not marked as resolved in the scanner report.

