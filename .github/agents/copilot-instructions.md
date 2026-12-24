# TuiVision Development Guidelines

<!-- MANUAL ADDITIONS START -->

## Verbindlicher Einstieg / Required starting point

DE: Arbeite im Repository TuiVision. Prüfe die Projektkonstitution und die nachstehenden
Build-, Test- und Freigaberegeln. Verwende `TuiVision.sln` für die projektweiten Prüfungen.
Halte gemeinsame Regeln in allen fünf Agenten-Dateien synchron und dokumentiere Abweichungen.
Bei Level-2-Arbeit die anwendbaren Sicherheitsstandards nennen, `N/A` begründen und die
Nachweise im Plan und in den Aufgaben festhalten. Sichere Eingabegrenzen, minimale
Berechtigungen und geschützte Zugangsdaten sind verbindlich. Prüfe anwendbare WCAG 2.2 AA
Kriterien und dokumentiere offene Nachweise. Pflege die Projektstatistik nach den markierten Regeln.

EN: Work in the TuiVision repository. Read the project constitution and the build,
test and delivery rules below. Use `TuiVision.sln` for solution-wide checks.
Keep shared rules in sync across all five agent files and document differences.
Name the applicable security standards for Level 2 work, justify `N/A`, and record
evidence in plans and tasks. Validate trust boundaries, apply least privilege and
protect credentials. Check applicable WCAG 2.2 AA criteria and record gaps in evidence.
Maintain project statistics according to the marked rules.

[Verbindliche Detailregeln / Required detailed rules](../../docs/agent-guidance.md):
Lies vor der Arbeit die Abschnitte zu deiner Aufgabe, insbesondere vor Änderungen an Code,
Architektur, Agentenwerkzeugen oder Spec-Kit-Presets.
Read the sections relevant to your task before work, especially before changing code,
architecture, agent tooling or Spec Kit presets.

Die aktuellen TuiVision-Verträge sind maßgeblich. Nutze `tv203s/` als schreibgeschützte
historische Referenz und halte die Drei-Achsen-Quellenpolicy bei abgeleitetem Verhalten ein.
Beachte den Coverage-Grenzwert von 70 Prozent und den DocFX-A11Y-Nachweis, wo anwendbar.
Current TuiVision contracts are authoritative. Treat `tv203s/` as a read-only historical
reference and apply the three-axis source policy to derived behavior. Observe the 70
percent coverage gate and the DocFX accessibility checks where applicable.

[Featureverlauf und technische Referenzen / Feature history and technical references](../../docs/agent-feature-context.md)

<!-- MANUAL ADDITIONS END -->

## Project Structure

```text
src/
tests/
examples/
docs/guides/examples/
```

## Commands

```bash
dotnet restore
dotnet build --configuration Release
dotnet test
dotnet test --collect:"XPlat Code Coverage" --settings coverlet.runsettings
dotnet format --verify-no-changes
dotnet test tests/TuiVision.Examples.SmokeTests/
cd tests/web-a11y && npm install && npx playwright install chromium && npm run test:docfx
docfx docfx.json && cd tests/web-a11y && npm run test:docfx
```

## Freigegebenes Assurance-Profil / Approved Assurance Profile

Die erhaltene Assurance-Basis ist das ausdruecklich freigegebene 13er-Profil mit
`secure-development-assurance-governance` v0.1.11, aktiviert mit Priorität 15.
Die bisherigen zwölf Presets und älteren Profile bleiben unverändert.
`status` ist strikt lesend; `review` benötigt einen ausdrücklich benannten
Kontext und Auftrag. Keine automatische GSDB-/C5-Prüfung oder Freigabe.
Produktquelle ist ausschließlich das veröffentlichte eigenständige GitHub-Repo.
Bedienung, Paketbindung, Evidence-Lücken und Grenzen:
`docs/maintenance/secure-development-assurance-integration.md`.

*The preserved assurance base is the explicitly approved thirteen-preset profile with
Assurance v0.1.11, enabled at priority 15. Preserve the existing twelve presets
and older profiles. Status is read-only; review requires an explicit context
and authority. No automatic GSDB/C5 assessment or approval. The published
standalone GitHub repository is the only product source. See the integration
record above for usage, provenance, evidence gaps and boundaries.*

## Intake lifecycle preset rollout / Intake-Lifecycle-Preset-Rollout

DE: TuiVision verwendet Authoring 0.3.2 (Prioritaet 64), Review 0.2.2 (65)
und Sequencing 0.2.4 (66). Abgeschlossene Serienmitglieder bleiben im Archiv;
die abgeschlossene Lieferreihe hat keine ausfuehrbaren Ziele. Historische
Receipts bleiben unveraendert und benoetigen einen eindeutigen Archivnachweis.
Die projektspezifische Requirements-Pruefung bleibt zusaetzlich verbindlich.
Release- und Pruefnachweise: `docs/maintenance/intake-lifecycle-preset-rollout.md`.

EN: TuiVision uses Authoring 0.3.2 (priority 64), Review 0.2.2 (65), and
Sequencing 0.2.4 (66). Completed members remain archived; the completed delivery
series has no executable targets. Historical receipts remain unchanged and need
unique archive evidence. Project-specific requirements validation remains
mandatory. Release and validation evidence:
`docs/maintenance/intake-lifecycle-preset-rollout.md`.

<!-- statistics-profile-2-guidance:begin -->
## Statistikprofil 2 / Statistics Profile 2

- Verbindlich sind `docs/project-statistics.config.json` und der markierte Profil-2-Block in `docs/project-statistics.md`; aktualisieren mit `render-project-statistics.*`.
- Profil 2 zeigt exakte KPI, Artefaktmix, 52-Wochen-Aktivitaet, Wochen- und kumulatives Volumen, belastbare Phasen oder Monatsfallback sowie Speedup-Vergleiche.
- Nur ASCII verwenden: Heatmap `0..4`, `-` fuer noch nicht abgelaufene Tage und Gauges `#`/`.`; jedes Textdiagramm bleibt hoechstens 100 Zeichen breit.
- Jede Grafik braucht genaue Zahlen und eine bilinguale CEFR-B2-Textalternative, Deutsch zuerst und Englisch danach.
- Methodik v2 wertet Git-getrackten Text und Bruttoaenderungen aus Nicht-Merge-Commits aus; Ledger, `STATS.md` und Binaerdaten bleiben ausgeschlossen.
- Referenzen dieses Repositories: `80` Zeilen/Arbeitstag konservativ und `125` Zeilen/Arbeitstag Thorsten-Solo. Speedup bleibt Lieferdichte, keine Stoppuhr- oder Personenbewertung.
- Dieser Vertrag ersetzt aeltere Visualisierungsvorgaben; historische Ledger-Eintraege und archivierte Profil-1-Diagramme bleiben unveraendert.
- Gemeinsame Aenderungen werden synchron in `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.github/copilot-instructions.md` und `.github/agents/copilot-instructions.md` gepflegt.

*Profile 2 is governed by the JSON configuration and generated marker block. Use ASCII `0..4`, `-`, and `#`/`.`, exact values, German-first bilingual CEFR-B2 alternatives, and a 100-character chart limit. Methodology v2 excludes the ledger, `STATS.md`, and binaries. This repository uses manual references of `80` and `125` lines per workday. Speedup describes delivery density, not stopwatch or personal performance. This contract supersedes older visualization rules while retaining historical entries and archived Profile 1 charts.*
<!-- statistics-profile-2-guidance:end -->

<!-- learner-a11y-baseline:start -->
## Hinweise zur Lernenden- und A11Y-Basis / Notes on the Learner and A11Y Baseline

- Verbindliche Zielgruppen ab dem ersten Ausbildungsjahr sind
  Fachinformatiker*innen, Kaufleute für IT-System-Management und Kaufleute für
  Digitalisierungsmanagement.
- Lern-, Bedien-, Governance- und Spec-Kit-Inhalte stehen auf Deutsch zuerst
  und Englisch danach, verwenden ungefähr CEFR B2 und erklären Fachbegriffe
  beim ersten Auftreten.
- Spec-Kit-Erfahrung wird nicht vorausgesetzt. Befehle, Artefakte, Zustände und
  Übergänge werden beim ersten Gebrauch verständlich eingeführt.
- Abhängigkeiten, Zustände und Entscheidungen erhalten eine vollständige
  textorientierte Erklärung; eine ausschließlich visuelle Darstellung genügt
  nicht.
- `Programmierung #include<everyone>` und WCAG 2.2 Level AA gelten als
  verbindliche Prüfbasis, soweit die Kriterien auf das Artefakt anwendbar sind.

*The binding audience starts in the first training year and includes IT
specialist apprentices and both IT management occupations. Learner, usage,
governance, and Spec Kit content is German-first/English-second at about CEFR
B2, explains technical terms at first use, assumes no prior Spec Kit
experience, and never relies on visual-only dependency, state, or decision
information. `Programmierung #include<everyone>` and WCAG 2.2 Level AA are the
review baseline wherever applicable.*
<!-- learner-a11y-baseline:end -->

<!-- BEGIN spec-kit-diagrams-completion -->
## Mermaid und Spec-Kit-Abschlussbericht / Mermaid and Spec Kit completion report

Neue Lastenhefte enthalten bei hilfreichen Abläufen, Zuständen oder Abhängigkeiten
lesbaren Mermaid-Quelltext im Markdown und eine gleichwertige Textalternative.
Bei einfachen Inhalten die Nichtanwendung kurz begründen. Diagramme bilden die
verbindlichen Text-/Manifestquellen ab; Farbe allein trägt keine Bedeutung.
Nach jedem vollständig abgeschlossenen Spec-Kit-Feature-Lauf den vollständigen
Ergebnisbericht im Chat anzeigen und im Feature-Verzeichnis als
`completion-report.md` versionieren. Einzelne Planungs-/Status-/Review-Kommandos
lösen keinen solchen Bericht aus; blockierte oder pausierte Läufe als
Zwischenbericht kennzeichnen. Vorlage: `.specify/templates/completion-report-template.md`;
Regel: `docs/spec-kit-diagrams-and-completion-reports.md`.
Ergebnis, Tests, Dokumentation, Git-gebundene Umfangszahlen, Verlauf und Restpunkte
belegen. Programmlogik von generierter Evidence, Git-Wandzeit von aktiver
Arbeitszeit und bestandene von ausgefallenen Prüfungen unterscheiden. Finale
Merge-/Sync-Evidence im Chat und bestehenden Closeout-Nachweis ergänzen; keine
zusätzlichen Commits allein für selbstreferenzielle Berichts-/Statistikwerte.
Diese Projektregel und lokale Vorlagen bei Spec-Kit-Updates erhalten.

*New intakes use readable Mermaid Markdown and equivalent text alternatives for
useful workflows, states or dependencies; justify omission for simple content.
Diagrams reflect authoritative text/manifests and never rely on color alone.
After each completed feature run, show the full outcome report in chat and
version completion-report.md in the feature directory using the shared template
and rule above. Individual planning/status/review commands do not trigger it;
paused/blocked runs receive interim reports. Evidence outcomes, tests, docs,
Git-bound counts, delivery history and remaining work. Distinguish code from
volume generated as evidence, elapsed from active time, and passed from failed
checks. Add final merge/sync proof in chat and existing closeout evidence, without
commits solely for self-referential counts or IDs. Preserve local rules/templates
across Spec Kit updates.*
<!-- END spec-kit-diagrams-completion -->

<!-- project-statistics-rollout:begin -->
## Statistik-Preset und Pflege / Statistics preset and maintenance

Das Profil `constitution-fifteen-governance-presets` enthält Statistik v0.1.5 mit Priorität 90.
`docs/project-statistics/config.json` steuert den getrennten UTC-/52-Wochen-Kontext.
Profil 2 bleibt kanonisch; Referenzmodelle im neuen Kontext bleiben aus.
Nach abgeschlossenem Feature/Implementierungsabschnitt Inhalte zuerst committen,
Update ausdruecklich beauftragen und vorab im Dry-Run pruefen. Beide Statistiken
aus derselben Inhaltsrevision pflegen, Ausgaben committen und lesend verifizieren.
Keine Personen-, Lernleistungs-, Qualitaets-, Sicherheits- oder KI-Produktivitaetsbewertung.
Bedienung: `docs/project-statistics/README.md`; Quellen und Abnahme:
`docs/maintenance/project-statistics-rollout-v010.md`. Kein automatischer
Spec-Kit-Lauf und keine Commit-/Push-/Merge- oder menschliche Freigabe durch das Preset.

The fifteen-preset profile includes statistics v0.1.5 at priority 90. Keep legacy Profile 2 authoritative; use the separate UTC context
with reference models disabled. After feature/implementation completion, commit
content first, preview an expressly authorized update, render both contexts,
commit outputs and verify read-only status. Statistics do not rate people,
learning, quality, security or AI productivity. See the repository-relative
usage and rollout records. Installation grants no feature or delivery authority.
<!-- project-statistics-rollout:end -->

<!-- project-statistics-pilot:begin -->
## Einheitliches Fleet-Profil / Shared fleet profile

DE: Level 0 und alle kanonischen Level-1/2-Ziele verwenden
`constitution-fifteen-governance-presets`. Die 15 Presets enthalten
`secure-development-assurance-governance` v0.1.11 (Priorität 15),
`project-statistics-governance` v0.1.5 (90) und
`constitution-governance` v0.1.6 (5). Die Quellrepos der Klasse
`preset` bleiben ausgeschlossen. Für Verfassungsbefehle auf Level 1/2
eine vertrauenswürdige Level-0-Quelle wählen. Installation ändert keine
Verfassung und startet weder Messung noch Rollout. Die bestehende Statistik
bleibt maßgeblich. Keine Bewertung von Lernenden durch Statistik.

EN: Level 0 and all canonical Level 1/2 targets use
`constitution-fifteen-governance-presets`. The 15 presets include
`secure-development-assurance-governance` v0.1.11 (priority 15),
`project-statistics-governance` v0.1.5 (90) and
`constitution-governance` v0.1.6 (5). Source repositories in the
`preset` class stay excluded. Select a trusted Level 0 source for
constitution commands on Levels 1/2. Installation does not change a
constitution or start measurement or rollout. Existing statistics stay
authoritative. Never use statistics to rate learners.
<!-- project-statistics-pilot:end -->

<!-- fleet-security-2026-12 -->
## Gemeinsame Sicherheitsprüfung / Shared security review

DE: Vor der Planung `constitution.md` und die passende Projektzeile lesen.
Auf Level 2 NIST SSDF und CWE Top 25 anwenden. Nach XVI–XIX Lieferkette,
Bedrohungen, Vertrauensgrenzen und Pflichten mit Begründung und Belegen prüfen.

EN: Read `constitution.md` and the relevant project row before planning.
Apply NIST SSDF and CWE Top 25 at Level 2. Under XVI–XIX assess supply
chains, threats, trust boundaries and obligations. Record reasons and evidence.
<!-- /fleet-security-2026-12 -->

<!-- source-reference-policy:begin -->
## Drei Achsen und fünf Rollen / Three axes and five roles

1. Akzeptierte TuiVision-Anforderungen, Spezifikationen, öffentliche Verträge
   und Tests sind die Norm für aktuelle Produktsemantik.
2. `magiblot/tvision` wird am freigegebenen Commit
   `af3a4295a88502aef39fc7e2b238c7d078d34688` und Tree
   `54d17f6848523c81c0225273e05324f6a201095c` zuerst als moderne
   Designreferenz geprüft. Es ist keine semantische Norm.
3. Borland-Dokumentation und `tv203s/` erklären historische Absicht,
   ursprüngliches Verhalten und Kompatibilitätsgrenzen.
4. Free Vision und Terminal.GUI sind unabhängige Vergleichsmeinungen.
5. `TVDEMOS/`, `TVFM/` und TuiVision-Beispiele sind Consumer-Evidence.

*Accepted TuiVision contracts define current product semantics. The pinned
Magiblot revision is reviewed first for modern design ideas but is not
normative. Borland and `tv203s/` define historical intent. Free Vision and
Terminal.GUI remain independent comparisons, while demos and examples provide
consumer evidence.*

## Verbindlicher Workflow / Required workflow

Bei materiell historisch berührten Änderungen gilt: aktuellen TuiVision-
Vertrag lesen; relevante Magiblot-Dateien am Pin prüfen; passende `tv203s`-
Implementierungen und erforderliche Header prüfen; Consumer und unabhängige
Implementierungen nur bei materieller Relevanz hinzuziehen; danach genau eine
Entscheidung dokumentieren: `AdoptModernization`,
`PreserveHistoricalIntent`, `IntentionalTuiVisionDeviation` oder `N/A`.

*For materially history-related changes, read the current TuiVision contract,
review relevant Magiblot files at the approved pin, review matching `tv203s`
implementations and required headers, consult consumers or independent
implementations when material, and record exactly one named disposition.*

## Konflikte, Provenienz und Gültigkeit / Conflicts, provenance, and validity

Quellenrang allein löst keinen Konflikt. Ein bestehender TuiVision-Vertrag gilt
bis zu seiner ausdrücklich genehmigten Änderung. Magiblot darf die moderne
Implementierungsform inspirieren, erzwingt aber keine C++-Vererbung, kein
Speicherlayout und keine Quelltextform. Materielle historische Abweichungen
werden sichtbar begründet.

Externe Checkouts bleiben außerhalb des verfolgten Repositorys. Gespeichert
werden nur Pin, Tree, geprüfte Pfade, Hashes, eigene Kurzfassungen und
Permalinks. Kopie, Übersetzung oder Vendorisierung externer Quellen ist nicht
Teil dieser Policy. Der Lizenzkontext ist `MultipartNotRepositoryWideMIT` und
wird nicht pauschal als repositoryweites MIT dargestellt.

Die Policy gilt `Prospective`. Abgeschlossene Evidence wird nicht rückwirkend
geöffnet. Re-Evaluation erfolgt nur bei `ChangedTuiVisionProductContract`,
`NewApprovedMagiblotPin` oder `MateriallyNewConsumerEvidence`. Ein neuer Pin
benötigt einen getrennten read-only Provenienz- und Delta-Review; bewegliche
Branches sind keine Evidence.

*Source rank alone never resolves a conflict. External checkouts stay outside
the tracked repository, source copying is excluded, and the multipart license
context is not simplified to repository-wide MIT. The policy is prospective;
only a changed product contract, a newly approved pin, or materially new
consumer evidence triggers re-evaluation.*

### TuiVision-Konformitätsprofil / TuiVision conformance profile

Das Profil `requirements/tvision-conformance-profile.json` überführt ausgewählte
Verhaltens-, Komponenten- und API-Verträge des freigegebenen Pins in eigene
TuiVision-Anforderungen. Der externe Quellbestand bleibt als Ganzes nicht normativ.
Geänderte Produktverträge lösen eine Neubewertung bisher akzeptierter Abweichungen
im betroffenen Umfang aus. Begründete C#-Anpassungen bleiben möglich.

The profile imports selected pinned behavior, component, and API contracts as
TuiVision requirements without making all upstream source normative. Changed
product contracts trigger reassessment of earlier deviations in the affected
scope. Justified C# adaptations remain possible.

DE: Terminal.Gui v2.6.0 (Commit `5cc059119ba9d2c8d8d8db3bb2f7980d7cea6118`,
Tree `15570a1bea3ac58f7d97ea0cba977bcca15e29c5`) dient dem technischen Vergleich der
.NET-Plattformanbindung. Treiberwahl und Größenwechsel am Zielhost belegen.
Audit 029 zu v1.9.0 bleibt historisch. Keine Übernahme als Produkt-API oder Laufzeitabhängigkeit.

EN: Use the pinned Terminal.Gui v2.6.0 revision for .NET platform comparison.
Verify driver selection and resize on each target host. Keep audit 029 on v1.9.0
as history. This does not import a product API or a runtime dependency.
<!-- source-reference-policy:end -->

<!-- tvision-alignment:begin -->
## Tvision-Angleichung / Tvision alignment

DE: Das TuiVision-Konformitätsprofil unter `requirements/tvision-conformance-profile.json`
überführt ausgewählte Bedien-, Komponenten- und API-Verträge des freigegebenen
tvision-Pins in neue TuiVision-Produktanforderungen. C#-Anpassungen und gezielte
API-/Formatbrüche benötigen Begründung und Migrationshinweise. macOS ist primär;
natives Windows und WSL2/Ubuntu sind sekundäre Kompatibilitätsumgebungen.
Gezielte OS-Aufrufe werden in C#-Plattformadaptern gekapselt; keine native
tvision-Pflichtbibliothek. Der tvdemo-Kern wird vor der breiten Angleichung
abgenommen. Die neue Reihe hat Vorrang, der Evidence-Folgeauftrag bleibt offen.

EN: The TuiVision conformance profile imports selected interaction, component,
and API contracts from the approved tvision pin as new TuiVision requirements.
Justify C# adaptations and targeted API/format breaks and document migration.
macOS is primary; native Windows and WSL2/Ubuntu provide secondary compatibility.
Encapsulate targeted OS calls in C# platform adapters without a required native
tvision library. Accept the tvdemo core before broad alignment. The new series
takes priority while the evidence follow-up remains open.

DE: Historische Serien, Receipts und Nachweise bleiben unverändert. Jede neue
Etappe prüft relevante offene Findings und verwendet TuiVision.sln, die fünf
70-Prozent-Coverage-Gates sowie die anwendbare WCAG-2.2-AA-/DocFX-A11Y-Prüfbasis.
Keine Aktivierung, Implementierung, Statistikmessung oder Remote-Aktion wird
allein durch diese Guidance autorisiert.

EN: Preserve historical series, receipts, and evidence. Each new stage checks
relevant open findings and uses TuiVision.sln, five 70-percent coverage gates,
and applicable WCAG 2.2 AA/DocFX checks. Guidance alone grants no activation,
implementation, statistics measurement, or remote authority.
<!-- tvision-alignment:end -->
