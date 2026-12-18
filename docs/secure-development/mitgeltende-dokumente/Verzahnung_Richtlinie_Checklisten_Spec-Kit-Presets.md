# Verzahnung Richtlinie, Checklisten und Spec-Kit-Presets

**Stand / Date:** 2026-10-20
**Version / Version:** 1.5.3
**Baseline-Version / Baseline version:** 3.4.4
**Verantwortliche Rolle / Responsible role:** Projekt- oder Ausbildungsverantwortung mit Security-Review / Project or training owner with security review
**Review-Zyklus / Review cycle:** jährlich und bei wesentlichen Änderungen / annually and after material changes
**Zielgruppe / Audience:** Alle vier IT-Ausbildungsberufe ab dem ersten Ausbildungsjahr, Entwickler*innen, Reviewer und KI-Agenten / All four IT training occupations from the first training year, developers, reviewers, and AI agents

## Zweck / Purpose

**DE:** Diese Datei zeigt die Verbindung zur Richtlinie Sichere Entwicklung, zu den zwoelf Checklisten und zu den Spec-Kit-Preset-Profilen. Die kanonische Flotte verwendet 15 Presets einschließlich Constitution Governance. Das verwaltete Zwölf-Preset-Profil ergänzt Model Routing und drei Intake-Presets; Profil 13 ergänzt Assurance, Profil 14 Project Statistics. Die Datei ist eine Lese- und Pruefbruecke und ersetzt keine projektspezifischen Nachweise.

**EN:** This file connects the related documents to the Secure Development Guideline, the twelve checklists, and the Spec Kit preset profiles. The canonical fleet uses 15 presets including Constitution Governance. The managed twelve-preset profile adds Model Routing and three Intake presets; profile 13 adds Assurance and profile 14 Project Statistics. The file is a reading and review bridge and does not replace project-specific evidence.

## Preset-Profile und Prioritaet / Preset Profiles and Priority

**DE:** Eine Preset-Prioritaet bestimmt die Aufloesungsreihenfolge beim Stapeln. Sie ist weder Wichtigkeitsstufe noch Ausfuehrungsbefehl. Das Teilprofil `model-routing-twelve-governance-presets` fuegt Model Routing auf Prioritaet 61, Intake Authoring auf 64, Intake Review auf 65 und Intake Sequencing auf 66 ein. Installation startet keinen Befehl und erteilt keine Delivery Authority.

**EN:** A preset priority defines resolution order when presets are stacked. It is neither an importance level nor an execution command. The underlying profile `model-routing-twelve-governance-presets` adds Model Routing at priority 61, Intake Authoring at 64, Intake Review at 65, and Intake Sequencing at 66. Installation starts no command and grants no delivery authority.

| Preset / Preset | Zweck / Purpose | Grenze / Boundary |
|---|---|---|
| `model-routing-governance` | Lokal erkannte Modelle providerneutralen Rollen zuordnen / Map locally discovered models to provider-neutral roles | Konkrete Modelle bleiben lokal; kein stiller Fallback / Concrete models remain local; no silent fallback |
| `intake-authoring-governance` | Intake erzeugen, lesen, aktualisieren oder logisch loeschen / Create, read, update, or logically delete an intake | Startet kein Review oder Feature / Starts no review or feature |
| `intake-review-governance` | Einzelne Intakes, Serien oder Kampagnen pruefen / Review single intakes, series, or campaigns | `Ready` erteilt keine Delivery Authority / `Ready` grants no delivery authority |
| `intake-sequencing-governance` | Reihenfolge, Abhaengigkeiten und `Eligible` bestimmen / Determine order, dependencies, and `Eligible` | `Eligible` startet keinen Lauf / `Eligible` starts no run |

## Wie diese Datei genutzt wird / How To Use This File

**DE:** Nutze diese Datei zu Beginn eines Spec-Kit-Laufs oder Reviews. Wähle die relevanten Zeilen aus, entscheide die Anwendbarkeit und danach getrennt den Umsetzungsstand, und verweise auf konkrete Evidenz. Für Auszubildende gilt: Erst verstehen, dann prüfen, dann dokumentieren.

**EN:** Use this file at the start of a Spec Kit run or review. Select the relevant rows, decide applicability and then the implementation state separately, and link concrete evidence. For apprentices: understand first, then review, then document.

## Zweiachsige Statuslogik / Two-Axis Status Logic

| Status | Bedeutung / Meaning |
|---|---|
| `Applicable` | Der Punkt gilt für den aktuellen Lauf und braucht Evidenz. / The item applies to the current run and needs evidence. |
| `N/A` | Der Punkt gilt nicht; die Begründung ist dokumentiert. / The item does not apply; the rationale is documented. |
| `Open` | Der Punkt gilt oder ist unklar; Folgearbeit ist nötig. / The item applies or is unclear; follow-up is needed. |

| Umsetzungsstatus / Implementation Status | Bedeutung / Meaning |
|---|---|
| `Fulfilled` | Die Anforderung ist umgesetzt und durch belastbare Evidenz belegt. / The requirement is implemented and supported by reliable evidence. |
| `Partly Fulfilled` | Ein Teil ist umgesetzt; Lücke, Restrisiko und Folgeaufgabe sind benannt. / Part is implemented; the gap, residual risk, and follow-up are named. |
| `Not Fulfilled` | Die Anforderung gilt, ist aber nicht umgesetzt. / The requirement applies but is not implemented. |
| `Not Assessed` | Die Umsetzung wurde noch nicht geprüft oder ist bei `N/A` nicht zu bewerten. / Implementation has not been assessed or is not assessed for `N/A`. |

Eine Statusangabe ohne Begründung und Evidenzpfad ist kein Auditnachweis. / A status without rationale and an evidence path is not audit evidence.

## Zentrale Mapping-Matrix / Central Mapping Matrix

| Mitgeltendes Dokument | Richtlinienbezug | Checklistenbezug | Spec-Kit-Preset | Typische Evidenz |
|---|---|---|---|---|
| `Gebrauch_kryptografischer_Massnahmen.md` | Kryptografische Mindestvorgaben, sichere Programmierung | CL_03, CL_08, CL_09 | `security-governance`, `architecture-governance` | Krypto-Review, S-ADR, Threat Model, Code-Review, Testnachweis |
| `Kompetenzprofile_und_Schulungsplan_Sichere-Entwicklung.md` | Qualifikation, Schulung, didaktische Nachvollziehbarkeit | CL_08, CL_09, CL_10, CL_12 | `a11y-governance`, `agent-parity-governance`, `security-governance` | Lernzielnotiz, Review-Protokoll, Aufgabenliste, Schulungsnachweis |
| `Leitlinie_Sichere-Programmierung.md` | Secure Coding, MSL, Fehlerbehandlung, Eingaben, Abhängigkeiten | CL_01, CL_05, CL_08, CL_09 | `security-governance` | Secure-Coding-Check, Sprachprofil, Dependency-Audit, MSL-Entscheidung |
| `Leitlinie_Sichere-Entwicklungs-Sandbox.md` | Sandbox-Freigabe, MSL-Toolchains, KI-Agenten, Mounts, Netzwerk, Public-Readiness | CL_05, CL_09, CL_10, CL_12 | `security-governance`, `architecture-governance`, `a11y-governance`, `cross-platform-governance`, `agent-parity-governance`, `autonomous-run-governance`, `parallel-autonomous-run-governance` | Sandbox-Freigabe, Isolationsnachweis, MSL-Support-Matrix, SBOM/Scan, Netzwerkentscheidung, Lastenheft |
| `Richtlinie_Secure-Development-Life-Cycle.md` | SDLC, Spezifikation, Planung, Umsetzung, Freigabe | CL_01 bis CL_12 | alle acht Presets | `spec.md`, `plan.md`, `tasks.md`, Review- und Abschlussnotiz |
| `Checkliste_Secure-Development-Life-Cycle.md` | Kompakter SDLC-Review | CL_01 bis CL_12 | alle acht Presets | Ausgefüllte SDLC-Kurzprüfung mit Status und Evidenzpfad |
| `Richtlinie_Changemanagement.md` | Nachvollziehbare Änderungen, Freigaben, Tests | CL_06, CL_08, CL_10, CL_12 | `agent-parity-governance`, `cross-platform-governance`, `security-governance` | Commit, PR/MR, Review, Testlauf, Änderungsnotiz |
| `Richtlinie_Dienstleister-und-Lieferantenbeziehungen.md` | Dependencies, Dienste, Lieferkette, Cloud-/Provider-Abhängigkeiten | CL_01, CL-02-12 (C3A), CL-02-13 (C5), CL_05, CL_07 | `security-governance`, `architecture-governance` | Dependency-Audit, SBOM, VEX, C3A/C5-Entscheidung, Lieferantenbewertung |
| `Richtlinie_Testmanagement.md` | Teststrategie, Sicherheits- und A11Y-Tests | CL_02, CL_04, CL_08, CL_10 | `security-governance`, `a11y-governance`, `cross-platform-governance` | Testplan, CI-Ergebnis, Coverage, A11Y-Smoke-Test, `N/A`-Begründung |
| `Richtlinie_Zugangssteuerung.md` | Identitäten, Rollen, Least Privilege, Secrets | CL_02, CL_03, CL_08, CL_10, CL_12 | `security-governance`, `architecture-governance`, `agent-parity-governance` | Berechtigungsmatrix, Secret-Scan, Rollenentscheidung, Sandbox-Konfiguration |
| `Datenschutzleitlinie.md` | Datenschutz, Testdaten, Logs, DPIA | CL_01, CL_08, CL_11 | `security-governance`, `architecture-governance`, `a11y-governance` | Datenflussnotiz, DPIA, Logging-Review, Testdatenkonzept |
| `Leitlinie_Sicheres-Softwaredesign.md` | Trust Boundaries, Defense in Depth, S-ADR, sichere Konfiguration | CL_02, CL_04, CL_08 | `architecture-governance`, `isaqb-architecture-governance`, `security-governance` | S-ADR, arc42 Abschnitt 8, Threat Model, Qualitäts- oder Risikoszenario |
| `BCM-Notfallhandbuch.md` | Wiederanlauf, Abhängigkeiten, Betriebsstabilität | CL_02, CL_05, CL_10 | `architecture-governance`, `isaqb-architecture-governance`, `security-governance` | Backup-/Restore-Notiz, CI/CD-Wiederanlauf, Provider-Risiko, Runbook |
| `Standardsregister_Sichere-Entwicklung.md` | Einheitliche Fassungen und Primärquellen | CL_01 bis CL_12 | alle acht Presets als Referenzrahmen | Standardfassung, Prüftag, Quelle, Migrationsentscheidung |
| `../Lernpfad_Sichere-Entwicklung_Lehrjahr-1-bis-3.md` | Sicherheit ab dem ersten Lern- und Entwicklungsauftrag | CL_01 bis CL_12 | alle acht Presets nach Anwendbarkeit | Lernstufe, Übung, Review, Reflexion, Folgeaufgabe |
| `THE-CASE-FOR-MEMORY-SAFE-ROADMAPS-TLP-CLEAR.*` | MSL-Präferenz, sichere Sprachwahl, Migrationsplanung | CL-08-12/13 (operative MSL-/Sprachprofil-Prüfung), CL_01/05/09 (Querschnitt) | `security-governance`, `architecture-governance` | MSL-Entscheidung, Nicht-MSL-Begründung, Roadmap, Lernnotiz |

## Swift und Memory-Safe Languages / Swift and Memory-Safe Languages

**DE:** Swift ist eine Memory-Safe Language. Die CISA-Unterlage nennt Swift im Appendix als MSL und beschreibt Swift als Sprache, die Apple 2014 veröffentlicht hat und die besonders für iOS-, watchOS- und macOS-Entwicklung genutzt wird. In dieser Workspace-Governance ist Swift daher auf der MSL-Erlaubnisliste. Trotzdem gilt: Swift ersetzt keine sichere API-Nutzung, keine Eingabevalidierung, keine sichere Fehlerbehandlung und keine Dependency-Prüfung.

**EN:** Swift is a memory-safe language. The CISA document lists Swift in the appendix as an MSL and describes it as a language Apple released in 2014 that is mainly used for iOS, watchOS, and macOS development. In this workspace governance, Swift is therefore on the MSL allow-list. Still, Swift does not replace secure API use, input validation, safe error handling, or dependency review.

## Mindestprüffragen für Spec-Kit-Läufe / Minimum Review Questions for Spec Kit Runs

| Frage / Question | Erwartung / Expectation |
|---|---|
| Welche mitgeltenden Dokumente sind berührt? / Which related documents are touched? | Zeilen aus der Mapping-Matrix auswählen und begründen. / Select and justify rows from the mapping matrix. |
| Welche CLs sind betroffen? / Which CLs are affected? | CL-Nummern im `plan.md`, `tasks.md` oder Review nennen. / Name CL numbers in `plan.md`, `tasks.md`, or review. |
| Welche Presets liefern passende Artefakte? / Which presets provide matching artefacts? | Preset-Liste, Versionen und relevante Templates dokumentieren. / Document preset list, versions, and relevant templates. |
| Wo liegt die Evidenz? / Where is the evidence? | Pfad, Link, PR, Test, Scan oder `docs/security/`-Artefakt nennen. / Name path, link, PR, test, scan, or `docs/security/` artefact. |
| Gibt es `N/A`? / Are there `N/A` decisions? | Kurze technische oder fachliche Begründung notieren; Umsetzung bleibt `Not Assessed`. / Record a short technical or functional rationale; implementation remains `Not Assessed`. |
| Wie ist der Umsetzungsstand? / What is the implementation state? | `Fulfilled`, `Partly Fulfilled`, `Not Fulfilled` oder `Not Assessed` mit Evidenz und Restrisiko. / Use an implementation value with evidence and residual risk. |

## Lastenheft als Spec-Kit-Intake / Requirements Document as Spec Kit Intake

**DE:** Ein Lastenheft, das spaeter direkt fuer `/speckit-specify` genutzt wird, soll die spaetere Pruefung bereits vorbereiten. Es nennt Zweck, Ausgangslage, Zielbild, Scope, Nicht-Ziele, Anforderungen, erwartete Artefakte, Akzeptanzkriterien und einen kopierbaren Prompt. Wenn Sicherheits-, Architektur-, A11Y-, Supply-Chain- oder Agenten-Governance betroffen ist, muss der Prompt beide Statusachsen, Evidenzpfad, Begründung, Restrisiko und Neubewertungs-Trigger ausdrücklich verlangen.

**EN:** A requirements document that will later be used directly with `/speckit-specify` should prepare the later review already. It names purpose, context, target state, scope, non-goals, requirements, expected artefacts, acceptance criteria, and a copyable prompt. If security, architecture, accessibility, supply chain, or agent governance is affected, the prompt must explicitly require both status axes, evidence paths, rationale, residual risk, and re-evaluation triggers.

## Didaktische Regel / Teaching Rule

**DE:** Für Auszubildende ab dem ersten Lehrjahr muss jeder Prüfpunkt in Alltagssprache erklärbar sein. Wenn ein Begriff wie `SBOM`, `VEX`, `SLSA`, `Threat Model`, `MSL`, `C3A` oder `C5` verwendet wird, muss das Dokument oder der Spec-Kit-Lauf einen kurzen erklärenden Satz oder einen Link auf die Lernfassung enthalten.

**EN:** For first-year apprentices, every review item must be explainable in everyday language. If a term such as `SBOM`, `VEX`, `SLSA`, `Threat Model`, `MSL`, `C3A`, or `C5` is used, the document or Spec Kit run must include a short explanation or link to the learning version.


## Versionshistorie / Version History

| Version | Datum / Date | Änderung / Change |
|---|---|---|
| 1.0.0 | 2026-07-10 | Erstes kontrolliertes Release als mitgeltendes Dokument der sichere-Entwicklung-Basis 3.0.0. / First controlled release as a related document of secure-development baseline 3.0.0. |
| 1.1.0 | 2026-07-17 | Preset-Verzahnung auf das verbindliche Siebenerprofil einschließlich `autonomous-run-governance` erweitert. / Extended preset alignment to the binding seven-preset profile including `autonomous-run-governance`. |
| 1.2.0 | 2026-07-19 | Preset-Verzahnung auf das verbindliche Achterprofil einschließlich `parallel-autonomous-run-governance` erweitert. / Extended preset alignment to the binding eight-preset profile including `parallel-autonomous-run-governance`. |
| 1.3.0 | 2026-08-02 | Oeffentliches Achterprofil und verwaltetes Elf-Preset-Profil getrennt; optionale Intake-Presets und vier Ausbildungsberufe ergaenzt. / Separated public eight-preset and managed eleven-preset profiles; added optional intake presets and four training occupations. |
| 1.4.0 | 2026-08-10 | Thorstens verwaltetes Flottenprofil auf zwoelf Presets angehoben; Model Routing auf Prioritaet 61 und seine lokale Modellgrenze ergaenzt. / Raised Thorsten's managed fleet profile to twelve presets; added Model Routing at priority 61 and its local-model boundary. |
| 1.5.0 | 2026-10-19 | Level-0-Konsolidierung: Baseline-Bindung und fachliche Konsistenz geprüft; Grenzen im Reviewbericht. / Level-0 consolidation: baseline binding and consistency reviewed; limitations recorded in the review report. |
| 1.5.1 | 2026-10-20 | Primärquellen-Nachprüfung und Baseline-Bindung 3.4.1; Details im Quellenabschluss. / Primary-source follow-up and baseline binding 3.4.1; see source closure report. |
| 1.5.2 | 2026-10-20 | Unabhängige Reviewkorrekturen, Quellenanker und Baseline 3.4.3. / Independent review corrections, source anchors and baseline 3.4.3. |
| 1.5.3 | 2026-10-20 | P3-Abschluss mit präzisen Quellenzuordnungen; Baseline 3.4.4. / P3 closure with precise source mappings; baseline 3.4.4. |

## Vollständige Profilkomposition / Complete Profile Composition

Kanonische Quelle / canonical source: `scripts/config/spec-kit-preset-profiles.json` und die dort gebundenen Matrizen / and its bound matrices. Versionen und Prioritäten werden dort gepflegt; keine zweite Versionsliste in dieser Datei. / Maintain versions and priorities there, not in a second list here.

| Profil / Profile | Anzahl / Count | Ergänzung / Addition |
|---|---:|---|
| `standard-eight-governance-presets` | 8 | Kompatibilitätsprofil / compatibility profile |
| `intake-review-nine-governance-presets` | 9 | Intake Review |
| `intake-authoring-ten-governance-presets` | 10 | Intake Authoring |
| `intake-sequencing-eleven-governance-presets` | 11 | Intake Sequencing |
| `model-routing-twelve-governance-presets` | 12 | Model Routing |
| `secure-development-assurance-thirteen-governance-presets` | 13 | Secure Development Assurance, Priorität / priority 15 |
| `project-statistics-fourteen-governance-presets` | 14 | Project Statistics |
| `constitution-fifteen-governance-presets` | 15 | Constitution Governance, Fleet-Standard / fleet default |
| `none` | 0 | Explizite Profilentscheidung, kein stiller Fallback / explicit decision, no silent fallback |

DE: Level 0 und die kanonischen Ziele auf Level 1 und 2 verwenden das 15er-Profil. Die Klasse `preset` ist ausgenommen. Die Registrierung allein beweist keine Installation. Eine höhere Profilzahl ist keine höhere Sicherheitsbewertung.

EN: Level 0 and canonical Level 1 and 2 targets use the fifteen-preset profile. The `preset` class is excluded. Registration alone does not prove installation. A higher profile count is not a higher security rating.

| Bestandteil / Component | Zuständigkeit / Responsibility | Grenze / Boundary |
|---|---|---|
| GSDB | Fachliche Anforderungen und CL-IDs / subject-matter requirements and checklist IDs | Projektspezifische Anwendbarkeit bleibt erforderlich / project applicability still required |
| `security-governance` | Sicherheitsanforderungen in Spec-Kit-Artefakten / security in Spec Kit artefacts | Keine vollständige GSDB-Abnahme / no full GSDB acceptance |
| `secure-development-assurance-governance` | Manifest-, Versions-, Hash- und Evidence-Bindung; Baseline, Delta, Closure, Image Impact / manifest, version, hash and evidence binding; four gates | Besitzt oder aktualisiert die GSDB nicht; kein menschlicher Freigabeersatz / does not own or update GSDB or replace human approval |
| `constitution-governance` | Verfassungen prüfen / Review constitutions | Keine automatische Änderung / No automatic edits |
| `project-statistics-governance` | Reproduzierbare Statistik und Methodik / reproducible statistics and methodology | Aktivität ist kein Sicherheitsnachweis / activity is not security proof |

DE: Der quartalsweise GSDB-Review prüft alle aktiven Presets auf Bezug und Aktualität. Die jährliche vertiefte Preset-Prüfung am 3. Oktober bleibt zusätzlich bestehen. Ein technischer Pass ohne semantischen Review ist kein fachlicher Pass. Der aktuelle Befundstand steht im [unabhängigen Korrekturbericht](../../maintenance/gsdb-p3-followup-2026-10-20.md); der [Bericht vom 19.10.](../../maintenance/gsdb-level0-review-2026-10-19.md) bleibt historisch.

EN: Quarterly GSDB review includes every active preset's relevance and currency. Annual in-depth preset review on 3 October remains additional. Technical validation without semantic review is not a subject-matter pass. Current findings are recorded in the independent correction report; the 19 October report is historical.



DE: Quellenanker: C3A v1.0 → CL-02-12 → architecture-governance (cloud-autonomy); C5:2026 v1.1.0 → CL-02-13 → architecture-governance (cloud-compliance). G7 AI-SBOM → CL-05-13/CL-09-15 → security-governance. Memory-Safe Roadmaps → CL-08-12/13 → security-governance, ergänzt durch Architekturentscheidungen; Überschneidungen sind bewusst und kein pauschaler Erfüllungsnachweis.

EN: Source anchors: C3A v1.0 → CL-02-12 → architecture-governance (cloud autonomy); C5:2026 v1.1.0 → CL-02-13 → architecture-governance (cloud compliance). G7 AI SBOM → CL-05-13/CL-09-15 → security-governance. Memory-Safe Roadmaps → CL-08-12/13 → security-governance, supported by architecture decisions; overlaps are deliberate and do not establish blanket fulfilment.


DE: Aktueller Arbeitsstand 3.4.4; fachlicher P3-Abschluss im verlinkten Bericht. Der Bericht zu 3.4.3 ist eine historische Nachprüfung. / EN: Current working revision 3.4.4; the linked report records P3 closure. Revision 3.4.3 review remains historical.
