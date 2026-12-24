# Prüfbericht zum Entwurf / Draft validation report

**Ergebnis: Entwurfsprüfungen bestanden; Aktivierungsvoraussetzungen offen.**
**Result: Draft checks passed; activation prerequisites remain open.**

## Bestand / Contents

- 8 Lastenheft-Entwürfe mit 64 Anforderungen und 42 Abnahmekriterien.
- 16 fachliche Familien, 48 historische Vertragszeilen, 75 gepinnte Header,
  149 aktuelle C#-Dateien und 236 öffentliche Typdeklarationen.
- 25 Governance-Vollkandidaten mit Patch und Basis-/Kandidatenbindungen.
- Keine aktive Produkt-/Konstitutions-/Serienänderung.

English: Eight drafts contain 64 requirements and 42 acceptance criteria.
The inventory maps 16 families, 48 old contracts, 75 headers, 149 C# files, and
236 public type declarations. There are 25 full governance candidates with a
patch and hash bindings. No active product, constitution, or series was changed.

## Prüfung der zweiten Fassung / Second edition checks

Der [Quellenvergleich](reference-review.md) erfasst die 30 Änderungen und 20
Terminal.Gui-Pfade. Die Prüfung umfasst die 75 Header, sieben Pilotdateien und
50 historischen Quellpfade mit eigenem Gegenstück am neuen Stand. 19 Header und
14 der 50 Pfade haben andere Inhalte. Die beiden Mengen überschneiden sich.
Die historischen Einträge blieben unverändert. Zwei zusätzliche Kontrollläufe
mit vertauschtem Terminal.Gui-Commit in Profil bzw. Inventar ergaben wie erwartet
`SRP011`. Beide Kopien wurden danach wiederhergestellt.

The review covers 30 commits and 20 Terminal.Gui paths. Checks include 75
headers, seven pilot files and all 50 audit paths with current counterparts.
The 19 changed headers and 14 changed audit files overlap. Old records are
unchanged. Two additional checks changed the Terminal.Gui commit in isolated
profile and inventory copies. Both failed as expected with `SRP011`. The copies
were restored. Source comparisons provide no host execution evidence.

## Ausgeführte Prüfungen / Executed checks

| Prüfung / Check | Ergebnis / Result | Grenze / Boundary |
| --- | --- | --- |
| Specify toolchain check | Pass | Lokale Toolverfügbarkeit / Local tools only |
| Serienvorschlag: Bash und PowerShell | Pass | Proposed, keine aktive Serie / Proposed, not active |
| Operationsvorschlag: Bash und PowerShell | Pass | Proposed, keine Veröffentlichung / Proposed, not published |
| Quellenpolicy-Kandidat: Bash und PowerShell | Pass | Isolierte Kopie, 13 Policy-Flächen / Isolated copy, 13 surfaces |
| 16 negative Quellenpolicy-Fälle, beide Einstiege | Pass | Kontrollierte Ablehnungen / Controlled rejections |
| 10 negative Profilkontrollen | Pass | Native Bibliothek, Copy, Plattform, Pin, API-Achsen, Interop, Sprache, Coverage, Pilot-Gate / Native library, copying, platform, pin, axes, interop, language, coverage, pilot gate |
| Struktur-/Hash-/Verweisprüfung | Pass, 234 Assertions | Dokument-/Metadatenebene / Documents and metadata |
| Fünf Agentblöcke und Konstitutionspaar | Pass | Kandidaten identisch im gemeinsamen Block bzw. Volltext / Candidate shared blocks and constitution texts agree |
| Governance-Patch: git apply --check | Pass | Anwendbarkeit am Basisstand; keine Anwendung / Applicability at baseline, no apply |

Die maschinenlesbaren Ergebnisse stehen in [validation-results.json](validation-results.json).
Die Negativkontrollen prüfen 16 Quellenpolicy-Mutationen und zehn weitere
Profilgrenzen. Wiederholung über zwei Shell-Einstiege ist keine zusätzliche
fachliche Coverage.

Machine-readable results are retained. Negative controls cover 16 policy
mutations and ten additional profile boundaries. Running both shell entry points
does not create additional functional coverage.

## Vorgefundene Basislücken / Pre-existing baseline gaps

Die aktive Quellenpolicy-Prüfung schlägt bereits wegen fehlender Markerpaare in
folgenden vier Dateien fehl:

- `.github/agents/copilot-instructions.md`
- `.specify/templates/spec-template.md`
- `.specify/templates/plan-template.md`
- `.specify/templates/tasks-template.md`

The active baseline policy already fails due to missing marker pairs in these
four files. Candidates supply the missing pairs; active files remain unchanged.

## Veröffentlichung und Installation / Release and installation

[PR 16](https://github.com/hindermath/spec-kit-preset-constitution-governance/pull/16)
enthält den Übernahmeweg. Der erste Windows-Lauf erkannte einen fest
vorgegebenen Pfadtrenner im Test. Nach der Korrektur bestanden macOS, Windows,
Ubuntu und CodeQL am [geprüften Stand](https://github.com/hindermath/spec-kit-preset-constitution-governance/actions/runs/51575729729).
Der ausdrücklich autorisierte Admin-Merge ersetzte die Eigenprüfung
des einzigen Code Owners. Die Branchregeln blieben unverändert.
Der [main-Lauf](https://github.com/hindermath/spec-kit-preset-constitution-governance/actions/runs/51575972308)
bestand. Nach erfolgreichem Build wurde das [Deployment](https://github.com/hindermath/spec-kit-preset-constitution-governance/actions/runs/51576017042)
für den geprüften Commit im Auftrag des Maintainers freigegeben.

Das [Release v0.1.6](https://github.com/hindermath/spec-kit-preset-constitution-governance/releases/tag/v0.1.6)
enthält ZIP, SPDX-Stückliste und Prüfsummen. Der Herkunftsnachweis stimmt mit
Workflow, Tag und Commit überein. Das ZIP ließ sich in UTC bytegleich erzeugen.
Alle 28 Dateien stimmen mit Git und der Installation überein. Die CLI übernahm
das entpackte Release per `--dev` und führt es daher als `local`. Die
Quellenbindung hält URL, Commit und ZIP-Prüfsumme fest. Priorität 5 blieb
erhalten. Die Matrixprüfung bestätigt 15 Presets, alle neun Prüfungen der
Agentenintegration bestanden. Die aktive Konstitution nennt bis zur separaten
Übernahme noch v0.1.5. Die bisherigen zusätzlichen Prüfungen bleiben gültig.

The first Windows run found a platform-specific path expectation in the test.
After correction all three platforms and CodeQL passed. The explicitly approved
admin merge covered the sole owner's review requirement. Branch rules stayed
unchanged. Main passed. The maintainer authorized deployment after the build.
ZIP, SPDX inventory, checksums and workflow provenance were verified. A UTC
rebuild matched the archive byte for byte. All 28 files match Git and the
installed package. The CLI records the extracted release as local. The source
lock binds the release URL, commit and digest. Priority 5, all 15 presets and
nine agent parity checks passed. The active constitution still lists v0.1.5
until separate adoption.

## Governance-Prüfungen auf macOS / Local governance checks on macOS

**Serienwerkzeuge bestanden.** Bash und PowerShell bestätigen den aktiven
Bestand und 167 historische Aussagen. Der lokale Prüfschritt aus dem
CI-Workflow bestätigt die Belege und ein unverändertes Arbeitsverzeichnis.
Der isolierte Test prüft die drei installierten Konfigurationsprüfer,
die Serienbelege, fünf positive und 24 negative Bestandsfälle sowie
19 abgelehnte Änderungen an der neuen Reihe. Er erfasst die gesperrte
Ausführung ohne Review, TVR07 vor TVR06 und die Rückkehr zum offenen
Folgeauftrag nach TVR08. Die neuen Belege und Reviews sind Testdaten.

Zehn alte Belege hängen direkt oder über eine Quelle vom alten Manifest ab.
Die Prüfung verwendet dafür eine temporäre Kopie mit alter Zuordnung und
[damaliger Quellenpolicy](historical-source-reference-policy.json).
Die Originalbelege blieben unverändert. Beide Shells liefern gleiche Ergebnisse.

**Vorschau bestanden.** Die [Freigabevorlage](constitution-approval.md)
bindet die [Vorschau](constitution-adoption-preview.json) des installierten
Presets an den [Volltext](governance-candidates/constitution.md). Bash und
PowerShell lieferten identische Ergebnisse ohne Schreibzugriff. Auf macOS
bestanden 49 Tests des installierten Presets einschließlich Routing. Vier
Windows-spezifische Fälle liefen auf dem Windows-Runner. Die Konstitution
und die Reihe bleiben unverändert.

**Regressionstests der vorigen Serienarbeit bestanden.** Der Release-Build von `TuiVision.sln` war
warnungsfrei. Alle 1.074 Tests bestanden im vollständigen lokalen Klon.
Eine Dateikopie ohne Git-Historie hatte zuvor 20 Nachweistests nicht bestanden.
Ein weiterer Lauf konnte den lokalen Testkanal in der Sandbox nicht öffnen.
Der erfolgreiche Lauf nutzte die Git-Historie und den lokalen VSTest-Kanal.
Die Buildzähler wurden nur in den Testkopien erhöht. Das Paket-Audit war
beim Restore deaktiviert.

**Series checks passed.** Both shell entry points verified current state and
167 historical statements. The local CI receipt step preserved the checkout.
The isolated test covers all three portable configuration validators, series
records, five positive and 24 negative baseline cases and 19 rejected changes.
It covers absent review, TVR07 ahead of TVR06 and the follow-up after TVR08.
New receipts and reviews are synthetic. Ten old receipts depend directly or
indirectly on the old manifest. Both shells agreed using the original policy
and manifest in a temporary projection. Original receipts stayed intact.

**Adoption preview passed.** Both installed shell entry points returned
the same read-only result. On macOS, 49 tests passed including routing.
Windows CI covered the four Windows-only cases. Approval remains pending.

**Earlier series regression checks passed.** Release built without warnings. All 1,074
tests passed in the full local clone after 20 evidence failures without Git
history and a blocked sandbox test socket. Only isolated build counters
changed. Restore ran without NuGet audit.

### Prüfungen wiederholen / Repeat checks

```powershell
pwsh -NoProfile -File scripts/validate-requirements-intake-alignment.ps1
bash scripts/validate-requirements-intake-alignment.sh
node scripts/tests/requirements-intake-series-tests.mjs
```

Für den Preset-Quellstand erklärt dessen README die Übernahmevorschau.
Die [Anwendbarkeit](common-contract.md) von NIST SSDF und CWE Top 25 gilt
auch hier. Geprüft wurden Pfadgrenzen, Prüfsummen, lokale Schreibziele und
abgelehnte Freigaben. `tv203s/` ist hier N/A, weil diese Werkzeuge kein
Turbo-Vision-Verhalten ändern. Textliche Zustände, Überschriften und
aussagekräftige Links unterstützen WCAG 2.2 AA (1.3.1, 1.4.1, 2.4.4, 2.4.6).
Geräte- und Bediennachweise bleiben offen.

The source README explains the adoption preview. NIST SSDF and CWE Top 25
apply to the tools. Checks cover path boundaries, digests, local write targets
and rejected approvals. Historical code review is N/A for tooling that
changes no Turbo Vision behavior. Text states, headings and descriptive
links support the listed WCAG 2.2 AA criteria. Device checks remain open.

## Vor Aktivierung / Before activation

Finale kanonische Intakes benötigen umgebundene Links, echte Receipts,
erneute Hashbindung und die verfahrensgebundenen Freigaben. Die jetzigen
DraftBindings sind keine bestandenen IntakeReceipt-Prüfungen.

Final canonical intakes need rebound links, real receipts, fresh hash binding,
and process-required exact approvals. Draft bindings do not constitute passed
IntakeReceipt validation.

## Nicht ausgeführte Nachweise / Unperformed evidence

Keine Coverage, keine DocFX-Regeneration, keine reale
macOS-/Windows-/WSL-Bedienabnahme und keine Screenreader-/Braille-Abnahme.
Es gab keinen Intake Review, Featurelauf, Statistikupdate oder Commit/Push/Merge in TuiVision.
Die Kandidatenprüfungen sind keine neue Security- oder A11Y-Freigabe.

No coverage, DocFX generation, real host interaction acceptance,
or screen-reader/Braille acceptance ran. No intake review, feature run,
statistics update, or TuiVision commit/push/merge occurred. Candidate checks do not grant
new security or accessibility approval.
