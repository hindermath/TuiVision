# Agent Parity Governance v0.5.0

Documentation Impact = UpdateRequired

## Deutsch

[Vorbereitung](release-0.5.0-preparation.json) auf Basis von v0.4.7.
Veröffentlichung, Archivprüfung und Einsatz im Zielprojekt sind getrennt zu
belegen. Die Prüfung startet weder Installation noch Verteilung.

Der Maintainer pflegt den Prüfblock im [Agentenzusatz](../templates/agent-file-addendum.md).
Für Lernende und Projektteams führt der Weg von der [README](../README.md)
über [Deutsch](user-guide.md) oder [Englisch](user-guide.EN.md) zum
[Beispiel](documentation-parity.md). Bei der Planung und am fertigen Diff
sind alle drei Befehle, sechs Vorlagen, beide Sprachfassungen, Beispiel,
Manifest und Prüfer gemeinsam zu prüfen. Nach Änderungen am Inventar, der
Vorlage, der Ausgabe oder dem Diff die Prüfung wiederholen. Die Änderungen
betreffen Preset und Anleitung. Kein Home Sync.

## English

[Preparation](release-0.5.0-preparation.json) based on v0.4.7. Publication,
archive verification and use in a target project require separate evidence.
Checks trigger no installation or distribution.

The maintainer owns the review block in the [agent addendum](../templates/agent-file-addendum.md).
Learners and project teams follow the [README](../README.md) through
[German](user-guide.md) or [English](user-guide.EN.md) to the
[example](documentation-parity.md). Review all three commands, six templates,
language partners, example, manifest and checker together at planning and
final diff. Recheck after changes to inventory, template, output or diff.
Distribution covers preset and guide. No Home sync.

## Lokale Prüfung / Local checks

```sh
python3 -B tests/test-documentation-parity.py
python3 -B scripts/check-documentation-parity.py tests/fixtures/parity/surfaces.json
pwsh -NoProfile -File tests/test-documentation-closeout.ps1
git diff --check
```

DE: Die Tests prüfen unter anderem fehlende und veraltete Anweisungen,
Vorlagenänderungen, unvollständige Ausgaben und lokale Ergänzungen.
Prüfergebnisse je Commit im PR festhalten. Die Textausgabe und Befehle
sind für die Tastatur nutzbar. Plattformabnahme und praktische Prüfungen
mit Screenreader und Braille nach WCAG 2.2 AA bleiben offen.

EN: Tests cover missing and stale instructions, template changes, incomplete
output and local extensions. Record results per commit in the PR. Commands
and text output support keyboard use. Platform acceptance and practical
screen reader and Braille checks against WCAG 2.2 AA remain open.

## Sicherheit / Security

DE: NIST SSDF, CWE Top 25 und OWASP Proactive Controls sowie Cheat Sheets
leiten die Eingabeprüfung. Das lokale Python-Werkzeug liest nur Projektdateien
und benötigt keine externen Pakete. STRIDE und CAPEC betreffen insbesondere
die Manipulation von Vorlagen und Referenzen. Pfade bleiben im Inventarordner,
Referenzen getrennt. Herkunft und Freigabe müssen Menschen prüfen. Für die
Veröffentlichung SBOM, SLSA-Herkunft und OpenSSF Scorecard prüfen. OWASP
SAMM bei der Wartung erneut bewerten. VEX derzeit N/A ohne konkreten Befund.
ASVS und Zero Trust sind für dieses lokale Werkzeug ohne Netzwerkdienst oder
Anmeldung N/A. AI-SBOM, BSI C3A und C5 sind für den lokalen Betrieb N/A,
da KI und gehostete CI nur Entwicklungswerkzeuge sind. DS-GVO, NIS2, CRA,
EU AI Act und DORA bleiben für Produkt, Werkzeuge und Organisation bei
unbekanntem Einsatzkontext offen.

EN: NIST SSDF, CWE Top 25 and OWASP Proactive Controls and Cheat Sheets
guide input checks. The local Python tool only reads project files and
requires no third-party packages. STRIDE and CAPEC concerns include tampering
with templates and references. Paths stay within the inventory directory and
references stay separate. People verify provenance and approval. Review SBOM,
SLSA provenance and OpenSSF Scorecard at release. Revisit OWASP SAMM during
maintenance. VEX is N/A without a specific finding. ASVS and Zero Trust are
N/A for this local tool without network service or sign-in. AI-SBOM, BSI C3A
and C5 are N/A for local operation as AI and hosted CI serve development
only. GDPR, NIS2, CRA, EU AI Act and DORA remain open for product, tooling
and organisation where deployment context is unknown.
