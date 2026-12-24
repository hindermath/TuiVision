# Governance-Änderungen und Anwendungsvoraussetzungen / Governance changes and prerequisites

Status: DraftForApproval. Alle Vollfassungen unter [governance-candidates](governance-candidates/)
sind vorgesehene Zielinhalte; ihre Ablage ändert keine aktuelle Norm.
Status: DraftForApproval. Full candidate files are intended target contents;
storing them does not change current policy.

## Quellenwechsel / Reference update

Der [getrennte Quellenvergleich](reference-review.md) dokumentiert Herkunft,
geänderte Verträge und Grenzen. Die aktive Regel bleibt bis zur gesonderten
Freigabe auf `57b6f56`. Die Kandidaten binden `af3a429` und Terminal.Gui v2.6.0
(`5cc0591`) an feste Dateibäume. Das Profil bindet die Inventardatei über
SHA-256. Änderungen erfordern erneute Prüfung aller Bindungen und des Patches.

The separate review records provenance, changed contracts and limits. Active
policy retains the old pin until approval. Candidate policy and profile require
both exact revisions and trees. Refresh the inventory digest and patch after edits.

## Änderungssatz / Change set

| Fläche | Änderung DE | Change EN |
| --- | --- | --- |
| Pflichtenheft und Quellenpolicy | tvision-Konformitätsprofil als neue TuiVision-Produktanforderung, .NET-11-Basis, OS-Interop und neue Priorität. | New product conformance profile, .NET 11 baseline, OS interop, and priority. |
| Beide Konstitutionen | Identischer Kandidat 1.21.0; MINOR wegen neuer lokaler Profil-/Plattformpflichten bei erhaltenen globalen Prinzipien. | Identical 1.21.0 candidate; MINOR adds local profile/platform obligations while preserving global principles. |
| Alle fünf Agentdateien | Identischer markierter Angleichungsblock; fehlende Quellenpolicy-Marker ergänzen. | Identical marked guidance block; add missing source-policy markers. |
| Spec-/Plan-/Tasks-/Konstitutionsvorlagen | Gleiches Profil und Quellenworkflow; Anwendung mit Evidenz statt alter pauschaler Semantikerhaltung. | Same profile/workflow with evidence rather than blanket old semantics. |
| Architektur und Laufzeitsicht | Neue Zielrichtung vor historisch bezeichneten Welle-2-Aufzeichnungen; Hostzustand/Cleanup getrennt vom Emulator. | New target above labeled historical records; separate host lifecycle from emulator. |
| Source-Policy-Validator | Schema 2.0 plus fest gebundenes Konformitätsprofil und negative Kontrollen. | Schema 2.0 with bound conformance profile and negative controls. |
| Intake-Konfiguration und Root-Reihenfolge | Neue priorisierte Reihe; abgeschlossene Serie und offener Evidence-Auftrag getrennt erhalten. | New priority series with completed history and open evidence task preserved separately. |

## Serienwerkzeuge / Series tools

`UpdateRequired`. Der Renderer erzeugt die lesbare Reihenfolge und die
Markierung des nächsten Schritts. Der Abgleich prüft die 167 historischen
Aussagen. Die Validierung prüft Belege, Abhängigkeiten und Zustände.
`scripts/requirements-intake-series.mjs` liefert den drei Werkzeugen eine
gemeinsame Auswertung. Die installierten Presets lesen weiterhin
`schemaVersion: "2.0"`. Nur TuiVision wertet `projectSchemaVersion: "2.1"` aus.

1. `collections.seriesManifest` wählt die neue Serie. Die bisherige Serie
   steht in `historicalSeriesManifests`. Alle zehn Abschlüsse und die durch
   T056 geschützten Verknüpfungen bleiben erhalten.
2. `openFollowUpIntakes` erhält den Auftrag zu EQA002, EQA004 und EQA010.
   `priorityPolicy` ordnet ihn hinter TVR08 ein. Der Abschluss aller acht
   Ziele verweist zur Prüfung des Folgeauftrags.
3. Ohne Serienprüfung fordert der Index anfangs die Prüfung von TVR01 an.
   Auch eine erfolgreiche Prüfung startet kein Feature. TVR03 sperrt die
   breite Angleichung bis zum Pilotabschluss. TVR06 und TVR07 dürfen nach
   TVR05 ihre Reihenfolge tauschen. TVR08 setzt beide Abschlüsse voraus.
4. Im neuen Modus schreibt der Renderer nur die beiden Root-Ansichten.
   Der historische Abgleich bleibt lesend. Nach späterer Veröffentlichung
   werden beide Ansichten neu erzeugt und gegen die endgültigen Belege geprüft.
   Die Vorschau im Patch enthält noch keine endgültigen Laufzustände.

The renderer produces the order and next step. Reconciliation checks the
167 historical statements. Validation checks evidence, dependencies and
lifecycle. Portable schema 2.0 remains intact. Only TuiVision reads project
extension 2.1. The ten completed targets and T056 links remain fixed.
Without a series review, the index requests review. A successful review
grants no execution authority. The pilot gates broad alignment. After
TVR05, stages 6 and 7 may complete in either order. Both gate TVR08.
The evidence follow-up remains open and comes next after all eight stages.
Only the two root views may be rendered in priority mode. Regenerate and
verify them against final receipts at publication.

## Konstitution übernehmen / Adopt the constitution

Das identische Paar 1.20.0 hat keinen Herkunftsvermerk. Dieser Vermerk
bindet die Dateien an den Projektkontext, die registrierte Elternfassung
und die installierten Ergänzungen. Die frühere Version v0.1.5 stoppte vor der Inhaltsprüfung. Im [Vollkandidaten](constitution-content-check.json)
sind acht fehlende Pflichtzeilen des Elternprojekts und 57 aus sechs
Ergänzungen nachgeführt. Die gesonderte Prüfung findet alle 169 Pflichtzeilen
des Elternprojekts und die Pflichten aller acht Ergänzungen.

Das installierte Preset v0.1.6 unterstützt `update --adopt-legacy --expected-sha256 HASH`. HASH bezeichnet
den SHA-256-Prüfwert der vorhandenen Kopien. Die [schreibfreie Vorschau](constitution-adoption-preview.json)
prüft Registrierung, Git-Stand, Historie beider Pfade, lokale Pflichtzeilen,
Versionsanstieg und sämtliche geltenden Eltern- und Presetregeln. Bereits
markierte oder voneinander abweichende Dateien sperren diese Übernahme.
Die Vorschau erteilt keine Schreibfreigabe. Vor Anwendung die Prüfung mit
dem installierten Preset am aktuellen Stand wiederholen.
Der alte Prüfwert, der Kandidatenprüfwert und die gesondert freigegebene
Vorschau müssen bei der Anwendung zusammenpassen.

The matching 1.20.0 copies lack a marker binding the context, registered
parent and installed addenda. The previous v0.1.5 stopped before content review.
The draft restores eight missing parent lines and 57 lines from six addenda.
The separate check covers all 169 parent requirements and eight addenda.
Installed v0.1.6 supports explicit legacy adoption. The preview checks the
registered repository, committed pair and history, local mandatory lines,
version increase and all current inherited and preset rules. Prior markers
or unequal files block adoption. Repeat preview before application.
Application requires the current digest, approved candidate and separately
approved preview to match.

Regelquellen / Rule sources:
- `.agents/skills/speckit-constitution-update/SKILL.md`
- `.agents/skills/speckit-intake-create/SKILL.md`, Schritt / step 14:
  `Write multiple active targets only after explicit approval of the proposal hash.`
- `.agents/skills/speckit-intake-series-create/SKILL.md`

## Freigabefähiger Ablauf / Reviewable activation sequence

1. Diesen Entwurf und seine Nachweisgrenzen fachlich prüfen.
2. [Kandidat und Vorschau](constitution-approval.md) gesondert freigeben.
   Vor Anwendung die Bindungen erneut prüfen, danach Status und Review prüfen.
3. Finale kanonische Intake-Dateien mit umgebundenen Links, echten Receipts,
   Hashes und blockierter Ausführung bis zu passenden Reviews herstellen.
4. Den exakten Serienvorschlag zur
   Freigabe vorlegen. Erst die konkret freigegebenen Stände aktivieren.
5. Seriengebundenen Intake-Review durchführen; Specify/Implementierung separat
   nach ihren Voraussetzungen und Befugnissen starten.

English: Review the draft, approve the candidate and preview, recheck the binding, apply and verify the pair,
build final bound intakes/receipts, obtain exact proposal approval,
activate only those versions, and run intake review. Start later feature work
only under its own gates and authority.

Keine Commit-, Push-, Merge-, Scan-, Statistik- oder Frameworkbefugnis entsteht
durch diesen Entwurf. Historische Receipts und externe Klone bleiben unverändert.
This draft grants no commit, push, merge, scan, statistics, or framework authority.
Historical receipts and external checkouts remain unchanged.
