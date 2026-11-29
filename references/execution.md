# Execution playbook

1. Scope: record commit, environment, allowed endpoints and explicit permission. Use local read-only inspection first; inventory tools actually available. Confirm test isolation, synthetic fixtures, cleanup plan and limits before any dynamic test.
2. Threat model: assets, roles, trust boundaries, data flow, external dependencies, abuse scenarios, impact and controls. Determine applicability per catalog control. Add application-specific invariants and tests for uncovered endpoints and roles.
3. Static: examine auth middleware and policy enforcement, input/output sinks, source/build secrets, dependency lockfiles, configuration, IaC and CI. Consider Semgrep/CodeQL (SAST), Gitleaks (secrets), OSV-Scanner/Trivy (SCA), Checkov (IaC). Use already installed tools with reviewed configuration; verify versions and actual scan coverage. Redact output. Do not auto-install, run untrusted build hooks or send proprietary source to remote services.
4. Dynamic: use existing integration suite or controlled test harness in an authorized isolated environment. ZAP passive checks, manual browser/API tests, and authorized bounded active tests can supplement static review. Never run active scans or load tests against production by default; never hit third-party billing/maps endpoints outside authorized sandbox. For auth/tenant flows use at least anonymous, two independent users/tenants, and admin test accounts if applicable. Assert denied requests AND unchanged persistent state. Check all equivalent endpoints and async jobs.
5. Dependency/infrastructure: assess production dependencies, transitive versions, deployment settings, access policies, TLS, storage, backups, rollback and monitoring. Scanner failures/timeouts are blocked, not passes. Validate false positives and report tool limitations.
6. Report: use redacted local evidence and reproducible test identifiers. Scope omissions, failures and limitations must be explicit. Severity is contextual, not just a scanner label. Critical/high findings and failed mandatory controls block release; incomplete applicable checks prevent GO. Lower findings still require owner review and tracked remediation.

## Reference frameworks (not a claim of compliance)

- OWASP ASVS 5.0.0: https://asvs.owasp.org/ — requirements for verification.
- OWASP WSTG: https://owasp.org/www-project-web-security-testing-guide/ — testing techniques; record actual version consulted.
- OWASP API Security Top 10 (2023): https://api-security.owasp.org/ — API risk categories, notably API6 sensitive business flows.
- OWASP GenAI Security Project: https://genai.owasp.org/ — for apps with LLM features.
- NIST SSDF: https://csrc.nist.gov/projects/ssdf — secure development lifecycle.
- FIRST CVSS: https://www.first.org/cvss/ — optional severity vector; document version and reasoning.

This baseline is original and thematic, not a verbatim reproduction or exhaustive requirement-by-requirement ASVS mapping. Do not invent exact OWASP requirement IDs.

## Change authorization

Follow `approval.md` before modifying any project or external state. Report proposals and stop for explicit approval of the current numbered plan. Installing scanners or writing test fixtures in the project is not implicitly allowed by an audit request.
