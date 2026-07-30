# ISMS pre-audit for a fictional IoT organization

## Objective

The exercise assessed whether a fictional IoT product company had the basic
governance, people, physical, and technical practices needed to operate an
effective information security management system (ISMS). It used ISO/IEC
27001:2022 and 27002:2022 as references without treating a classroom pre-audit
as certification evidence.

## Method

1. Define organizational context, locations, services, regulated data, and ISMS
   boundaries.
2. Inventory assets across software, hardware, information, communications, and
   facilities; assign owners and strategic value.
3. Select controls based on risk rather than attempting superficial coverage of
   every control.
4. Record current evidence, implementation gaps, and uncertainty separately.
5. Build a statement-of-applicability worklist with rationale, accountable role,
   target milestone, and verification method.

## Representative gap register

| Domain | Observed gap | Priority action | Verification |
|---|---|---|---|
| Governance | Security policy lacked formal approval and review | Establish ownership, executive approval, communication, and annual review | Approval record and sampled staff awareness |
| Projects | Security requirements entered too late | Add threat and privacy reviews to project gates | Review records from sampled projects |
| Assets | Inventory was incomplete and ownership unclear | Define lifecycle, classification, and accountable owners | Reconcile discovery data against the register |
| Cloud | Shared responsibilities and supplier obligations were unclear | Document the responsibility matrix and security clauses | Contract sample and control evidence |
| Incidents | Roles existed but procedures and exercises were immature | Define triage, escalation, notification, root-cause review, and exercises | Tabletop results and corrective actions |
| People | Training was irregular and not measured | Introduce role-based recurring training | Completion and comprehension metrics |
| Privileged access | Approvals, expiry, and review were inconsistent | Centralize inventory, enforce MFA and expiry, and review regularly | Sample active and terminated access |
| Vulnerability management | Scanning and patch decisions were ad hoc | Set coverage, severity-based service levels, exceptions, and retesting | Coverage and aging metrics |
| Data leakage | Monitoring did not cover all important channels | Map sensitive data flows before selecting preventive controls | Detection tests across representative channels |
| Environment separation | Development, test, and production boundaries varied | Separate identities, data, networks, and deployment authority | Access and deployment-path review |

## Reporting principle

A control percentage without supporting evidence can create false precision.
The useful outputs are the evidence gap, risk rationale, accountable owner,
target state, and a test that demonstrates completion.

## Provenance and ethics note

This summary is a new English condensation of an individually attributed UNIR
pre-audit. The organization is fictional. ISO control identifiers are used only
for reference; no standard text is reproduced. Tool-generated graphics,
fictional personal names, source spreadsheets, and vendor material are excluded.
