# Technical security audit plan

This reconstructed plan demonstrates how to turn a broad request to "audit the
company" into a bounded, authorized engagement.

## 1. Establish authority and scope

- Obtain written authorization, named technical contacts, escalation paths, and
  test windows before collecting data.
- List in-scope systems, interfaces, environments, and third-party boundaries.
- Define prohibited actions and stop conditions, especially for production.
- Agree how critical findings will be communicated outside normal reporting.

## 2. Build the baseline

- Review architecture, asset inventory, data flows, prior incidents, and security
  policies.
- Classify assets by business impact and data sensitivity.
- Confirm assumptions with system owners rather than treating scanner output as
  ground truth.

## 3. Execute in controlled phases

| Phase | Purpose | Typical output |
|---|---|---|
| Preparation | Authorization, access, backups, and communication | Signed scope and rules of engagement |
| Architecture review | Trust zones, Internet exposure, identity, and data flows | Test hypotheses and coverage map |
| Technical assessment | Configuration review, vulnerability analysis, and approved manual testing | Reproducible findings with protected evidence |
| Risk analysis | Correlate findings with assets and realistic impact | Prioritized risk register |
| Closure | Validate conclusions and agree remediation | Technical report, executive summary, and action plan |

Web testing should use a recognized guide such as the OWASP Web Security Testing
Guide. Network and system testing can draw from NIST SP 800-115 and OSSTMM,
selecting only controls relevant to the agreed scope. Combining references does
not remove the need to document exactly what was and was not tested.

## 4. Preserve evidence responsibly

- Record timestamps, tool versions, commands, and target scope.
- Minimize collection and redact secrets or personal data from reports.
- Separate raw evidence from report-ready excerpts and restrict access to both.
- Retest remediations and label unverified assumptions clearly.

## Provenance and ethics note

This is a generalized rewrite of an individually attributed audit-plan
assignment for a fictional online bookstore. Company names, budgets, staffing
claims, university wording, and appendices were omitted. It is a planning example,
not authorization to assess any real system.
