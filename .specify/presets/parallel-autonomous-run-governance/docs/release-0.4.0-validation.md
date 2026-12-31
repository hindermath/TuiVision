# v0.4.0 · Vorbereitung / Preparation

**UpdateRequired** · [Paketstand / Package record](release-0.4.0-preparation.json)

## Deutsch

Der Repository-Maintainer pflegt den Koordinator, Befehle und Vorlagen auf
`main`. Vom [Einstieg](../README.md) gelangen Nutzende und Prüfende zu
[Planung und Abschluss](documentation-impact.md). Die neue Mindestversion
von Autonomous ist 0.6.0. Prüfe den Leserpfad erneut bei Änderungen am
Ergebnisvertrag. Diese Paketänderung verteilt keine Dateien in die Home Runtime.

Die lokalen macOS-Tests mit PowerShell 7 prüfen synthetische Aufträge,
Git-Arbeitsordner, Prüfsummen, Wiederaufnahme und gemeinsame Dokumentpfade.
Prüfe mit `tests/test-autonomous-preset-dependency.ps1` und
`tests/test-worker-series.ps1` bei benachbarter Autonomous-Quelle.
Dokumentation und Versionshistorie prüfen `tests/test-documentation-closeout.ps1`
und `tests/test-release-documentation.ps1`. Tastaturbefehle und Textmeldungen
unterstützen WCAG 2.2 AA. Für diesen Stand bleiben Screenreader, Braille,
weitere Plattformen und Feldeinsatz separat nachzuweisen. Veröffentlichung
und Archivprüfung sind eigene Schritte.

## English

The repository maintainer owns the coordinator, commands and templates on
`main`. The [entry point](../README.md) leads users and reviewers to
[planning and closeout](documentation-impact.md). Autonomous 0.6.0 is
the new minimum. Recheck this path when the result contract changes. This
package change distributes no files to a home runtime.

Local PowerShell 7 tests on macOS cover synthetic tasks, Git worktrees,
digests, recovery and shared documentation paths. Run
`tests/test-autonomous-preset-dependency.ps1` and
`tests/test-worker-series.ps1` beside the Autonomous source checkout.
Run `tests/test-documentation-closeout.ps1` and
`tests/test-release-documentation.ps1` for documentation and release
history. Keyboard commands and text output support WCAG 2.2 AA. Screen
reader, Braille, other platforms and field use need separate evidence for
this version. Publication and archive verification are separate steps.

## Sicherheitsumfang / Security scope

| Standard | DE | EN |
|---|---|---|
| NIST SSDF, CWE Top 25, STRIDE, CAPEC | Nachweismanipulation, Pfadgrenzen und Wiederverwendung alter Ergebnisse prüfen | Test evidence tampering, path boundaries and stale results |
| OWASP ASVS | N/A für die lokale Dateiprüfung ohne neuen Webdienst | N/A for local file checks without a new web service |
| SBOM, SLSA, OpenSSF Scorecard | Liefernachweise bei Veröffentlichung prüfen | Review supply-chain evidence at publication |
| VEX, AI-SBOM | N/A für diesen Diff ohne bewertete Schwachstelle oder ausgeliefertes Modell | N/A for this diff with no vulnerability disposition or shipped model |
| Zero Trust, OWASP SAMM | Lokale Prüfinstanz und isolierte Worker beibehalten, Regressionstests pflegen | Retain trusted local checks and isolated workers, maintain regression tests |
| BSI C3A, BSI C5 | N/A für lokale Prüfungen ohne Cloud-Auswahl | N/A for local checks without cloud selection |
| NIS2, CRA, EU AI Act, DORA | Open für Produkt, Werkzeuge und Betreiber bis zur Einsatzprüfung | Open for product, tooling and operator pending deployment review |
