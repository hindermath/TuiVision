# Parallel Autonomous Run Governance v0.4.1

## Deutsch

Der Serientest nutzt eine eigene Variable für die Runner-Konfiguration und
lässt die automatische PowerShell-Variable `$PROFILE` unverändert.
Koordinator, Befehle und Schemata bleiben wie in v0.4.0. Der Maintainer
prüft den [Einstieg](../README.md), die [Installation](getting-started.md)
und beide Handbücher erneut bei Änderungen am Paket oder am Test.
Prüfe auf macOS mit PowerShell 7 den Serientest und PSScriptAnalyzer,
die Dokumentation und die Versionshistorie. Die [Vorbereitung](release-0.4.1-preparation.json)
ist getrennt vom späteren Tag- und Archivnachweis. Keine neue Feldabnahme.

## English

The series test stores runner configuration separately and preserves
PowerShell's automatic profile variable. Coordinator behavior, commands
and schemas remain unchanged. The maintainer reviews installation and
both guides on package or test changes. Run the synthetic series,
PSScriptAnalyzer, documentation and history checks on macOS with PowerShell 7.
Release publication and archive verification are separate. No new field run.

| Standard | DE | EN |
|---|---|---|
| NIST SSDF, CWE Top 25, STRIDE, CAPEC | Nachweismanipulation, Pfadgrenzen und Wiederverwendung alter Ergebnisse prüfen | Test evidence tampering, path boundaries and stale results |
| OWASP ASVS | N/A für die lokale Dateiprüfung ohne neuen Webdienst | N/A for local file checks without a new web service |
| SBOM, SLSA, OpenSSF Scorecard | Liefernachweise bei Veröffentlichung prüfen | Review supply-chain evidence at publication |
| VEX, AI-SBOM | N/A für diesen Diff ohne bewertete Schwachstelle oder ausgeliefertes Modell | N/A for this diff with no vulnerability disposition or shipped model |
| Zero Trust, OWASP SAMM | Lokale Prüfinstanz und isolierte Worker beibehalten, Regressionstests pflegen | Retain trusted local checks and isolated workers, maintain regression tests |
| BSI C3A, BSI C5 | N/A für lokale Prüfungen ohne Cloud-Auswahl | N/A for local checks without cloud selection |
| NIS2, CRA, EU AI Act, DORA | Open für Produkt, Werkzeuge und Betreiber bis zur Einsatzprüfung | Open for product, tooling and operator pending deployment review |
