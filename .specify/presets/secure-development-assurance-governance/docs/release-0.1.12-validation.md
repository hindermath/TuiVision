# Dokumentprüfung vor der ersten Änderung / Document checks before the first change v0.1.12

<!-- current-package: 0.1.12 -->

## Deutsch

Bash und PowerShell prüfen das gebundene Manifest und melden unabhängige
Fehler der aufgeführten Dokumente in einem Lauf. Der
[Nachweisvertrag](../templates/secure-development-evidence-contract.md)
trennt die Prüfung von Korrekturen durch die Projektintegration. Im
Regressionstest erscheinen fünf betroffene Pfade. Beide Validatoren enden
mit Code 2 und lassen die Nachweise unverändert.

Der Patch von v0.1.11 auf v0.1.12 erhält bestehende Befehle und
Schemas. Die [Vorbereitung](release-0.1.12-preparation.json) bindet die
fachlichen Änderungen an den Quellcommit vor der Versionsanpassung. Die
Freigabe umfasst nur den Pull Request. Veröffentlichung, Prüfung von
Tag und Archiv mit SHA-256 sowie eine Verteilung stehen aus.

## English

Bash and PowerShell check the bound manifest and report independent issues
with its documents in one run. The
[evidence contract](../templates/secure-development-evidence-contract.md)
keeps corrections with the project integration. The regression test
identifies five affected paths. Both validators exit with code 2 and
leave the evidence unchanged.

The patch from v0.1.11 to v0.1.12 preserves existing commands and
schemas. The [preparation record](release-0.1.12-preparation.json) binds
the functional changes to the source commit before version alignment.
Only the source pull request is in scope. Publication, tag and archive
verification with SHA-256, and distribution remain pending.

Documentation Impact: **UpdateRequired**. Owner: preset maintainer.
Audience: users and reviewers. Reader path: README → guides → preparation.
Canonical source: `preset.yml` and the linked source files. Recheck after
package or installation changes.
