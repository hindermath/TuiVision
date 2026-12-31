# Intake Series Checklist

- [ ] A schema-2.0 requirements configuration resolves all target paths through
      the declared portable roles and collection paths.
- [ ] Every target path is explicit, unique, repository-relative, and hashed.
- [ ] Visible order contains every target exactly once.
- [ ] Roots equal the zero-indegree target set.
- [ ] Every edge uses an accepted type and correct binding flag.
- [ ] `RequirementsGovernanceGate` is used only for a binding predecessor that
      must complete before the dependent intake becomes eligible.
- [ ] An active delivery series has exactly one current `Eligible` target; a `Completed` series has none; eligibility
      grants no delivery authority.
- [ ] An `Idle` series has zero targets, roots, dependencies, and eligible
      candidates.
- [ ] The graph is order-consistent and acyclic.
- [ ] Material ambiguity is recorded as `NeedsClarification`.
- [ ] Write authority is current and bounded.
- [ ] Read, status, and next remain read-only.
- [ ] No downstream command is started implicitly.
- [ ] Bash and PowerShell validators agree.

## Abgeschlossene Serien / Completed Series

`Completed`-Mitglieder liegen in der konfigurierten Archivsammlung. Noch
nicht abgeschlossene Serienmitglieder liegen in der aktiven Sammlung;
Backlog und History sind keine ausfuehrbaren Serienquellen. Eine laufende
Serie darf archivierte Vorgaenger enthalten. Eine abgeschlossene Serie
behaelt ihre Mitglieder und hat null `Eligible`-Ziele (`eligibleCandidate: N/A`).

`activeIntakeCount` zaehlt die physischen passenden Dateien direkt in der
aktiven Sammlung; das zusaetzliche Feld `activeSeriesTargetCount` zaehlt nur
aktive Serienmitglieder. `seriesTargetCount` umfasst auch archivierte Mitglieder.
`SeriesManifest` erlaubt eigenstaendige aktive Intakes ausserhalb der Serie.
Ein fehlendes leeres Aktivverzeichnis zaehlt dort als null; ein Dateipfad statt
eines Verzeichnisses bleibt ungueltig. `DirectoryStrict` verlangt das aktive
Verzeichnis und gleicht dessen Bestand mit den aktiven Serienmitgliedern ab.

Die Pruefung meldet Status-/Ablagewidersprueche als `RIG017`, verschiebt aber
keine Dateien. Eine Korrektur benoetigt einen eigenen Aenderungsauftrag.

*Completed members belong to the configured archive. Non-completed members
belong to the active collection; backlog and history are not executable
sources. Active series may retain archived predecessors. Completed series
retain all members and expose no eligible candidate. Physical active files,
active series members, and all series members have separate counts.
SeriesManifest permits standalone active intakes and an absent empty active
directory. DirectoryStrict requires that directory and compares its contents
with active series members. RIG017 reports lifecycle mismatches without moving
files or granting repair authority.*

## Physische Pfadgrenzen / Physical path boundaries

DE: Collection-Pfade muessen sich auf unterschiedliche Orte innerhalb des
Repositories aufloesen. Ein aktives Ziel darf auch ueber Symlinks nicht im Archiv
liegen. Unbekannte Serien- oder Zielzustaende sind Fehler. Bestehende Receipt-Ziele
und Repository-Dateiquellen werden vor dem Lesen einschliesslich ihrer
Elternverzeichnisse auf Containment geprueft. Ein Fehler erteilt keine Reparatur-
oder Ausfuehrungsbefugnis und aendert keine historische Evidence.

EN: Collection paths must resolve to distinct in-repository locations. An active
target cannot reside in the archive through a symlink. Unknown series or target
states are errors. Existing receipt targets and repository file sources undergo
containment checks, including parent directories, before reading. A failure
grants no repair/execution authority and changes no historical evidence.

## Geprüfte Vorgängerergebnisse / Verified predecessor outputs

DE: Prüfe vor jedem Wechsel und nach Unterbrechungen erneut die freigegebene Reihenfolge, verbindliche Vorgänger und Ergebnisse. Für geprüfte Übergaben im Manifest requireHandoffs auf true setzen. Binde je abgeschlossenem Ziel eine eigene Ergebnisdatei mit handoffPath relativ zum Repository und handoffSha256 über die Originalbytes. Bei ISG010 anhalten. Die Anzeige des nächsten Ziels erteilt keine Startfreigabe.

EN: Before every transition and after interruptions revalidate approved order, binding predecessors and outputs. Set requireHandoffs to true in the manifest for verified handoffs. Bind a distinct output per completed target using repository-relative handoffPath and handoffSha256 over raw bytes. Stop on ISG010. Showing the next eligible target never authorizes starting it.

- [ ] DE: Auftrag · Repository · Feature · Versuch · Eingabestand · eingesetzte Werkzeuge · Ergebnis · Prüfsumme. Ohne Pflichtmodus bleiben bisherige Manifeste gültig. Angegebene Paare werden immer geprüft. Nach Änderung neue Freigabe einholen, alte Versuche getrennt erhalten. Archivprüfung prüft nur die Struktur der Übergabe.
- [ ] EN: Task · repository · feature · attempt · input revision · tools used · output · digest. Legacy manifests default to false. Supplied pairs are always validated. Seek renewed approval after changes and preserve earlier attempts separately. Archived validation checks handoff structure only.

## Gemeinsame Fachregeln / Shared requirements

DE: Nutze für jede gemeinsame Regel eine stabile ID, eine maßgebliche Quelle und deren
freigegebene Version mit SHA-256. Ordne jeder betroffenen Stufe die Regel-ID, den
anwendbaren Fall, den Sollwert und die Nachweisstelle zu. Änderungen machen die betroffenen
Prüfungen bis zur erneuten Bestätigung ungültig. Erhalte frühere Fassungen.

EN: Give each shared rule a stable ID, one authoritative source and its approved version
with SHA-256. Map each applicable step to the rule ID, case, expected value and evidence
location. Changes invalidate affected checks until reconfirmed. Preserve earlier versions.

## Übergabe prüfen / Verify handoff

DE: Setze bei autonomen Serien `requireHandoffs` beim Erstellen. Prüfe vor jedem Wechsel
alle direkten Vorgänger, deren aktuelle Übergabedateien, SHA-256, Review- und Ablaufstatus.
Sperre bei Abweichung die abhängigen Schritte. `next` bleibt lesend. Der beauftragte
Koordinator startet den eindeutig zulässigen Nachfolger nach erfolgreicher Prüfung im
freigegebenen Umfang selbst. Bei fehlendem Auftrag nur die nächste Aktion anzeigen.

EN: Set `requireHandoffs` when creating autonomous series. Before each transition check all
direct predecessors, current handoff files, SHA-256, review status and expiry. Hold
dependent steps on drift. `next` remains read-only. The authorized coordinator starts the
unique eligible successor automatically after validation within its mandate. Without
authority show only the next action.

## Nutzungshilfe / Reader help

DE: Abhängigkeiten und Reihenfolge vorhandener Arbeitsaufträge erklären, ohne ihre Arbeit zu starten. Diese Vorlage ist ein auszufüllender Starter, kein bestandener Nachweis. Vorhandene passende Evidence weiterverwenden.
Die bestehenden technischen Feldnamen und Statuswerte nicht übersetzen oder
nur zum Bestehen eines Tests verändern. Einführung, Begriffe, Beispiel,
Ergebnis und Fehlerhilfe stehen im [deutschen Leserpfad](https://github.com/hindermath/spec-kit-preset-intake-sequencing-governance/blob/main/docs/user-guide.md).

EN: Explain dependencies and order of existing work requests without starting their work. This template is a starter to complete, not passed evidence. Reuse suitable existing evidence.
Keep technical field names and states unchanged; never alter them just to pass.
See the [English reader path](https://github.com/hindermath/spec-kit-preset-intake-sequencing-governance/blob/main/docs/user-guide.EN.md)
for introduction, terms, example, result and troubleshooting.

DE: Bei gemeinsamen Regeln enthält `sharedRequirements` den relativen `path` und
`normalizedSha256`. Jedes Mitglied bindet denselben Wert in `sharedRequirementsSha256`.
Der Validator prüft die Bindung. Das fachliche Review bleibt erforderlich.

EN: For shared rules set `sharedRequirements` with relative `path` and
`normalizedSha256`. Set each member's `sharedRequirementsSha256` to that digest.
The validator checks this binding. Semantic review remains required.
