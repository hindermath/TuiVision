# parallel-autonomous-run-governance v0.5.0

[Versionsdaten / Version record](release-0.5.0-preparation.json) · [Deutsch](user-guide.md) · [English](user-guide.EN.md)

**Documentation Impact — UpdateRequired**

Die Kampagne prüft die geplanten Schreibpfade und vergleicht Dokumente vor jeder Übergabe und beim Abschluss. Git-Diagnosen bleiben von Pfaden getrennt. Unabhängige Serien können trotz eines Konflikts weiterlaufen. Benötigt die passende Autonomous-Fassung mit documentation-links.

Validate cumulative documentation before worker handoff.

## Prüfung / Verification

DE: Der Maintainer prüft Manifest, Installationsbeispiel, Befehle und beide Handbücher mit `tests/test-documentation-closeout.ps1` und `tests/test-release-status.ps1` am PR-Stand. Bei Änderungen diese Prüfungen wiederholen. Die Freigabe von v0.4.1 bleibt auf den damaligen Stand begrenzt. Für v0.5.0 sind Release, Commit und Archivprüfsummen gesondert nachzuweisen. Die Installationsprüfung ersetzt keine persönliche Abnahme.

EN: The maintainer checks the manifest, installation example, commands and both manuals at the PR head with the two scripts above. Rerun after changes. Prior evidence covers v0.4.1 only. Verify the release, commit and archive digests separately for v0.5.0. Personal acceptance remains a separate decision.
