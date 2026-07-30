# UNIR Cybersecurity Master's Portfolio

A concise, public-safe selection of work from the Master's Degree in
Cybersecurity at Universidad Internacional de La Rioja (UNIR).

This repository presents reconstructed notes and sanitized examples rather than
original submissions. It focuses on the reasoning and methods that remain useful
outside their original academic scenarios.

## Contents

| Area | Artifact | Focus |
|---|---|---|
| Master's thesis | [Thesis index](thesis/README.md) | IoT security-testing methodology and its maintained sibling repository |
| Secure development | [Threat modeling](secure-development/threat-modeling.md) | Assets, trust boundaries, STRIDE triage, and DREAD-based prioritization |
| Secure development | [Technical audit plan](secure-development/audit-plan.md) | Scoping and sequencing a controlled security assessment |
| Governance | [ISMS pre-audit](governance/isms-pre-audit.md) | ISO/IEC 27001:2022 gap analysis and remediation planning |
| Forensics | [Evidence acquisition](forensics/evidence-acquisition.md) | Cold, memory, and live-disk acquisition methodology |
| Ethical hacking | [Windows Metasploitable3 case study](ethical-hacking/windows-metasploitable3.md) | MS17-010 validation, controlled exploitation, and defensive lessons |

## Publication boundaries

The source archive included private evidence, third-party teaching material,
group submissions, examinations, vendor files, and live network data. None of
those files are reproduced here. See [NOTICE.md](NOTICE.md) for provenance and
the deliberate exclusion record.

All scenarios in this repository are fictional, controlled, or sanitized. Test
systems only when you own them or have explicit written authorization.

## Validation

Run:

```bash
python3 tools/validate.py
```

The validator checks local Markdown links, ASCII path names, and a conservative
set of patterns that should not appear in a public portfolio.

## License

The license applies only to Ignacio Pineda's original text and reconstructed
code in this repository. Attribution, trademarks, standards, and referenced
third-party material remain with their respective owners. See [LICENSE](LICENSE)
and [NOTICE.md](NOTICE.md).
