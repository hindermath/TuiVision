# Lokale Serien 0.3.0 / Local series 0.3.0

<!-- current-package: 0.3.0 -->

## Deutsch

Dokumentationsauswirkung `UpdateRequired`. Der Koordinator unterstützt
[optionale lokale Serien](worker-series.md). Ein Wechsel von 0.2.13 auf
0.3.0 ergänzt die Steuerung ohne Migration vorhandener Einzellauf-Manifeste.
Die [Vorbereitung](release-0.3.0-preparation.json) bindet den Ausgangscommit.
Tag, Archiv, Installation, Plattform-Feldtests und Verteilung bleiben offen.

Der lokale Gegenversuch auf macOS mit PowerShell 7 konnte vor der Änderung
den zweiten Auftrag mit uncommittierter Eingabe nicht ausführen. Der Test
`pwsh -NoProfile -File tests/test-worker-series.ps1` verwendet echte temporäre
Git-Arbeitsordner und einen synthetischen Runner. Er prüft unabhängige
Serien, eine gemeinsame Ressource, Stop, Resume, einen gescheiterten
Versuch, fehlende Übergaben und veränderte Ergebnisse.

## English

The coordinator supports [optional local series](worker-series.md).
Version 0.3.0 extends 0.2.13 without migrating single-feature manifests.
The preparation record identifies the starting commit. Tag, archive,
installation, platform field tests and rollout remain pending.

Before the change the local macOS PowerShell 7 regression could not run the
second request with uncommitted input. The test above uses real temporary
Git worktrees with a synthetic runner. It exercises independent series,
a shared resource, stop, resume, an unsuccessful attempt, missing handoffs
and changed results.

DE: Die [Nachweisvorlage](../templates/parallel-autonomous-evidence-template.md) erklärt
die optionale Zählung je Feature. Diese Ergänzung ändert weder Befehle
noch Datenformate und aktiviert keine Datenerfassung.

EN: The [evidence template](../templates/parallel-autonomous-evidence-template.md) describes
optional per-feature counts. This addition leaves commands and data formats
unchanged and does not enable data collection.
