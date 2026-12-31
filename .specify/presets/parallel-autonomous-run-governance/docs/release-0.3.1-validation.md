# Übergabe an den Testjob / Test job handoff

<!-- current-package: 0.3.1 -->

## Deutsch

Dokumentationsauswirkung `UpdateRequired`. Der Test für lokale Serien übergibt
vier Pfade mit `$using:` an den PowerShell-Hintergrundjob. Die acht
Diagnosen von `PSUseUsingScopeModifierInNewRunspaces` in Home Baseline
PR #446 bleiben als Prüfregel aktiv. Koordinator, Befehle und Schema
bleiben gegenüber 0.3.0 unverändert.

Für die Gegenprobe muss das vertrauenswürdige Preset Autonomous Run neben
diesem Preset liegen. Starte im Paketordner
`pwsh -NoProfile -File tests/test-worker-series.ps1`. Der Test nutzt
synthetische Worker und prüft auch Stop und Wiederaufnahme.
Die [Vorbereitung](release-0.3.1-preparation.json) dokumentiert den Ausgangsstand.
Tag, Archiv und Installation werden bei Veröffentlichung separat geprüft.

## English

The local series test captures four paths with `$using:` for its background
job. The analyzer rule that flagged eight diagnostics in Home Baseline
PR #446 stays enabled. Coordinator, commands and schema are unchanged
from 0.3.0. Place the trusted Autonomous Run preset alongside this preset
and run the command above from the package directory. The synthetic workers
exercise stop and resume. The preparation record describes the starting point.
Tag, archive and installation are checked separately at publication.
