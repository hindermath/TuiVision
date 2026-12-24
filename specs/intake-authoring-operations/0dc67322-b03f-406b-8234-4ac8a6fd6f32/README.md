# TuiVision an tvision angleichen / Align TuiVision with tvision

**Status: DraftForApproval.** Acht Lastenhefte und Governance-Änderungsvorlagen
liegen zur fachlichen Prüfung vor. Aktive Intakes, Konstitutionen, Frameworkcode
und historische Nachweise wurden nicht geändert. IAD008–IAD010 autorisieren diesen
Dokumentensatz; Aktivierung und Implementierung sind nicht erteilt.

**Status: DraftForApproval.** Eight requirements intakes and governance change
candidates are ready for review. Active intakes, constitutions, framework code,
and historical evidence remain unchanged. IAD008–IAD010 authorize this draft package,
not activation or implementation.

## Zweite Fassung / Second edition

[Quellenvergleich und Abnahmefälle](reference-review.md) · [Prüfbericht](validation-report.md)

Die acht Lastenhefte verwenden `magiblot/tvision` am Stand `af3a429`.
Terminal.Gui v2.6.0 (`5cc0591`) ergänzt die technische Prüfung der .NET-Treiber.
Der erste sichtbare Vergleich bleibt der Kalender im tvdemo-Kern mit About und
Event Viewer. Beim Ändern der Terminalgröße müssen Fenster, Fokus und Bedienung
zusammenpassen. Die Prüfung umfasst auch die Rückkehr zum normalen Terminal.

The eight drafts use upstream tvision at `af3a429`. Terminal.Gui v2.6.0
(`5cc0591`) informs .NET driver design. The pilot checks the calendar with About
and Event Viewer, focus after resize and restoration of the host terminal.

## Lesepfad / Reading path

1. [Freigegebene Entscheidungen](approved-decisions.md) — Ziel und Befugnisse.
2. [Gemeinsamer Ziel- und Qualitätsvertrag](common-contract.md) — Quellen,
   Plattform, Security, A11Y und spätere Tests.
3. [Konformitätsinventar](conformance-inventory.md) und
   [maschinenlesbarer Bestand](conformance-inventory.json).
4. [Abhängigkeiten](dependency-map.md) und
   [Serienvorschlag](series-proposal.json).
5. Die acht Lastenhefte unten.
6. [Governance-Änderungsplan](governance-change-plan.md),
   [Vollkandidaten](governance-candidates/) und
   [Patch zur Prüfung](governance.patch).
7. [Prüfergebnisse und Grenzen](validation-report.md).

English: Read decisions, common contract, inventory, dependencies, the eight
intakes, governance changes, and validation evidence in that order. All essential
relationships are explained in text as well as Mermaid source.

## Lastenhefte / Requirements intakes

| Position | Entwurf / Draft |
| --- | --- |
| 1 | [Produktvertrag und tvision-Konformitätsprofil](staging/intakes/Lastenheft_Tvision-Konformitaetsprofil.md) / Product contract and tvision conformance profile |
| 2 | [Host-Terminalbetrieb und Eingabegrundlage](staging/intakes/Lastenheft_Tvision-Host-Terminalbetrieb.md) / Host terminal lifecycle and input foundation |
| 3 | [Interaktiver tvdemo-Kern und Framework-Kernsemantik](staging/intakes/Lastenheft_Tvision-Tvdemo-Kern.md) / Interactive tvdemo core and framework core semantics |
| 4 | [Vollständige View-, Desktop-, Menü- und Darstellungsverträge](staging/intakes/Lastenheft_Tvision-Views-Desktop-Darstellung.md) / Complete view, desktop, menu, and display contracts |
| 5 | [Dialoge, Formulare und Standardcontrols](staging/intakes/Lastenheft_Tvision-Dialoge-Controls.md) / Dialogs, forms, and standard controls |
| 6 | [Editor-, Datei- und Textanwendungen](staging/intakes/Lastenheft_Tvision-Editor-Dateien.md) / Editor, file, and text applications |
| 7 | [Ressourcen, Hilfe und gezielte Formatmigration](staging/intakes/Lastenheft_Tvision-Ressourcen-Hilfe.md) / Resources, help, and targeted format migration |
| 8 | [Erweiterte Referenzanwendung und Gesamtabnahme](staging/intakes/Lastenheft_Tvision-Gesamtabnahme.md) / Extended reference application and overall acceptance |

## Vereinbartes Ziel / Agreed target

Bedienung, Komponenten und API sollen dem gepinnten relevanten tvision-Framework
in Etappen entsprechen. Gezielte API-/Formatänderungen und begründete C#-Anpassungen
sind erlaubt. Der tvdemo-Kern mit Menü, Status, Desktop, About, Calendar und Event
Viewer ist der erste Produktnachweis vor der breiten Angleichung.

Interaction, components, and API align with the relevant pinned tvision framework
in stages. Targeted API/format breaks and justified C# adaptations are allowed.
The defined tvdemo core is the first product proof before broad alignment.

macOS ist primär für Entwicklung und Abnahme. Natives Windows und WSL2/Ubuntu
sind sekundäre Kompatibilitätsumgebungen. OS-Aufrufe werden in C# gekapselt; keine
native tvision-Pflichtbibliothek. Die neue Reihe hat Vorrang; der Evidence-
Provenienzabschluss bleibt sichtbar offen.

macOS is primary for development and acceptance. Native Windows and WSL2/Ubuntu
are secondary compatibility environments. Encapsulate OS calls in C#, without a
required native tvision library. The new series takes priority; the evidence-
provenance task stays visibly open.

## Was bereits prüfbar ist / What can be reviewed now

Der Bestand enthält 48 historische Vertragszeilen, 75 gepinnte Header und
149 aktuelle C#-Dateien mit 236 öffentlichen Typdeklarationen. Alle sind einer
Etappe zugeordnet. Dies ist ein vollständiger Katalog auf dieser Erfassungsebene,
keine Behauptung vollständiger Member- oder Verhaltensgleichheit. Etappe 1
vervollständigt und prüft die konkreten Member-Verträge vor Umsetzung.

The inventory covers 48 historical contracts, 75 pinned headers, and 149 current
C# files with 236 public type declarations, each assigned to a stage. Coverage is
complete at this catalog level, not proof of member/behavior equivalence.
Stage 1 refines and reviews concrete member contracts before implementation.

25 Governance-Vollkandidaten enthalten beide Konstitutionen, alle fünf
Agentflächen, Pflichtenheft/Reihenfolge, Quellenpolicy/Profile, Architektur,
Vorlagen und Source-Policy-Prüfung. `governance-bindings.json` bindet sie an
die aktuellen Basisbytes. `governance.patch` ist ein prüfbarer Vorschlag,
kein Auftrag zum Anwenden.

The 25 full candidates cover both constitutions, all five agent surfaces,
requirements/order, source policy/profiles, architecture, templates, and policy
validation. Bindings record current baseline bytes. The patch is review material,
not an instruction to apply it.

Die damalige Python-Vorlage liegt als Textarchiv mit der Endung `.py.txt` vor.
Ihr Inhalt und seine Prüfsumme sind unverändert. Für Prüfungen gilt ausschließlich
`scripts/validate-source-reference-policy.py` im Projektstamm.

The historical Python candidate is stored as a `.py.txt` text attachment. Its
bytes and digest are unchanged. Use only the current repository validator.

## Stand vor Aktivierung / Pre-activation status

Die Serienwerkzeuge bestehen die isolierte Prüfung mit acht neuen Zielen,
zehn abgeschlossenen Vorgängern und dem offenen Evidence-Auftrag. Die aktive
Konfiguration bleibt auf der bisherigen Serie. Der [Governance-Plan](governance-change-plan.md)
erklärt die getrennten Prüfungen.

**[Freigabe der Konstitution 1.21.0 vorbereiten](constitution-approval.md)**.
Constitution Governance v0.1.6 ist veröffentlicht und in TuiVision installiert.
Die schreibfreie Vorschau besteht in beiden Shells. Die aktive Version bleibt
1.20.0, bis der konkrete Kandidat und die Vorschau freigegeben und angewandt sind.

Vor Veröffentlichung der Serie brauchen die Entwürfe endgültige Links,
echte Belege und eine Freigabe für die exakten Prüfsummen. Vier fehlende
Quellenpolicy-Markierungen sind nur in den Kandidaten ergänzt. Die
[Vorlage für den Index](governance-candidates/Pflichtenheft.candidate.md)
trägt einen eigenen Dateinamen, damit die Werkzeuge nur einen aktiven Index finden.

The isolated test covers eight new targets, ten completed predecessors
and the open evidence task. The current configuration still uses the old
series. Installed v0.1.6 passed both shell previews. Review the
[approval record](constitution-approval.md). Version 1.20.0 remains active
pending separate approval and application of the exact 1.21.0 candidate.
Rebind links, produce real receipts and obtain exact approvals before publication.
Four missing policy markers are fixed only in the candidates. The proposed
index has a distinct name to keep the live index unique.

## Nachweisgrenze / Proof boundary

Der [Prüfbericht](validation-report.md) trennt den lokalen Release-Build und
die Regressionstests von der noch offenen Abnahme des künftigen Frameworks.
Der tvision-Klon blieb beim Vergleich beider Stände unverändert.

The report separates the local Release build and regression tests from
future framework acceptance. Both tvision revisions were inspected read-only.
