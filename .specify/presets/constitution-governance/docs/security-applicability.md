# Sicherheits-Anwendbarkeit / Security applicability

Stand: 2026-12-18. Gegenstand ist das lokale, verteilbare Spec-Kit-Preset
`constitution-governance` v0.1.5, kein bereitgestellter Webdienst.

| Standard / framework | Einstufung / disposition | Nachweis / evidence |
|---|---|---|
| NIST SSDF, CWE Top 25 | Anwendbar / applies | CI, Regressionstests, Codex Security Standard Scan, Bedrohungsmodell |
| CAPEC, STRIDE | Anwendbar / applies | [Bedrohungsmodell](threat-model.md) |
| SBOM, SLSA-Provenance | Anwendbar / applies | SPDX 2.3 im Release-Workflow, GitHub Build-Attestation |
| OpenSSF Scorecard | Ergaenzende Pruefung / supporting review | Oeffentliche Repository-Einstellungen und PR-Gates |
| OWASP ASVS | N/A: keine Web-, HTTP- oder API-Runtime / no service runtime | Lokaler CLI-Umfang |
| AI-SBOM, EU AI Act | N/A: KI ist Entwicklungswerkzeug, keine ausgelieferte KI-Runtime / development tooling only | Preset enthaelt keine Modelle oder Inferenz |
| VEX | N/A: keine bekannte Schwachstelle in ausgelieferten Komponenten zu bewerten / no known component finding | Nur Python-Standardbibliothek als Laufzeitabhaengigkeit |
| Zero Trust, BSI C3A, BSI C5 | N/A fuer das ausgelieferte Preset; GitHub ist Entwicklungs- und Release-Infrastruktur / tooling only | Kein Cloud-Service im Produktbetrieb |
| NIS2, CRA, DORA | Scope projekt- und organisationsabhaengig; dieses Preset trifft keine regulatorische Produktentscheidung / downstream scope remains open | Bei einer konkreten Level-2-Anwendung getrennt bewerten |
| OWASP SAMM, Cheat Sheets, Proactive Controls | Ergaenzende Entwicklungsreferenzen / supporting references | Wartung und Sicherheitsreviews |

Diese Matrix ersetzt keine Sicherheitsfreigabe eines aufnehmenden Projekts.
This matrix does not approve the security of a consuming project.
