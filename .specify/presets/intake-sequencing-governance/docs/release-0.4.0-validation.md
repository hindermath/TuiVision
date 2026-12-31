# intake-sequencing-governance v0.4.0

[Versionsdaten / Version record](release-0.4.0-preparation.json) · [Deutsch](user-guide.md) · [English](user-guide.EN.md)

**Documentation Impact — UpdateRequired**

Bei vereinbarten gemeinsamen Regeln prüft der Validator die Quelle und die Prüfsumme jedes Mitglieds. Nur der beauftragte Koordinator darf nach einer gültigen Übergabe fortfahren.

Verify shared requirements before successor selection.

## Prüfung / Verification

DE: Der Maintainer prüft Manifest, Installationsbeispiel, Befehle und beide Handbücher mit `tests/test-documentation-closeout.ps1` und `tests/test-release-status.ps1` am PR-Stand. Bei Änderungen diese Prüfungen wiederholen. Die Freigabe von v0.3.0 bleibt auf den damaligen Stand begrenzt. Für v0.4.0 sind Release, Commit und Archivprüfsummen gesondert nachzuweisen. Die Installationsprüfung ersetzt keine persönliche Abnahme.

EN: The maintainer checks the manifest, installation example, commands and both manuals at the PR head with the two scripts above. Rerun after changes. Prior evidence covers v0.3.0 only. Verify the release, commit and archive digests separately for v0.4.0. Personal acceptance remains a separate decision.
