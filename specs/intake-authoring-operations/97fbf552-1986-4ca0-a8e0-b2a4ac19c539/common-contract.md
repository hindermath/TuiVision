# Gemeinsamer Ziel- und Qualitätsvertrag / Shared target and quality contract

**Status: DraftForApproval.** Dieses Dokument ist eine Änderungsvorlage und keine aktive Produktnorm.
**Status: DraftForApproval.** This is a change candidate, not an active product contract.

## Begriffe und Ziel / Terms and target

Ein Intake ist ein begrenzter Arbeitsauftrag für einen späteren Spec-Kit-Lauf.
Konformität bedeutet hier nachgewiesene Übereinstimmung mit vereinbarten Verhaltens-
und API-Verträgen; sie bedeutet keine Quelltext- oder C++-Speicherlayoutidentität.
An intake is a bounded work request for a later Spec Kit run. Conformance means
evidenced agreement with specified behavior and API contracts, without source or
C++ memory-layout identity.

TuiVision setzt die ausgewählten Bedien-, Komponenten- und API-Verträge des
tvision-Pins als eigene genehmigte Anforderungen um. Jede relevante Familie wird
umgesetzt oder als ausdrückliche Produktabweichung entschieden. Eine technische
Ähnlichkeit oder bestandene alte Tests ersetzen diese Abnahme nicht.
TuiVision implements selected interaction, component, and API contracts from the
tvision pin as its own approved requirements. Each relevant family is implemented
or explicitly decided as a product deviation. Technical similarity or old passing
tests do not replace this acceptance.

## Quellen und Migration / Sources and migration

- tvision: `af3a4295a88502aef39fc7e2b238c7d078d34688`, Tree
  `54d17f6848523c81c0225273e05324f6a201095c`; keine beweglichen Branches als Evidence.
- Terminal.Gui v2.6.0: `5cc059119ba9d2c8d8d8db3bb2f7980d7cea6118`, Tree
  `15570a1bea3ac58f7d97ea0cba977bcca15e29c5`. Der [Quellenvergleich](reference-review.md)
  trennt .NET-Technik, Produktverhalten und die historische v1.9.0 aus Audit 029.
  Es entsteht keine Paketabhängigkeit.
- `tv203s/` erklärt historische Absicht und bleibt unverändert. Relevante .c/.cc
  und erforderliche Header sind vor abgeleiteter Umsetzung zu prüfen.
- Quellenkopie, Quellübersetzung und Vendorisierung sind ausgeschlossen.
  Lizenzkontext: `MultipartNotRepositoryWideMIT`.
- API- und Formatänderungen sind gezielt erlaubt. Geänderte Tests werden auf den
  neuen Vertrag zurückgeführt; eine Anpassung allein zum Bestehen ist unzulässig.
- Alte Nachweise bleiben historisch; das neue Profil löst eine prospektive
  Neubewertung nur seines betroffenen Vertragsumfangs aus.

English: Use the exact tvision revision and tree. Terminal.Gui is a technical
reference at v2.6.0. Audit 029 stays on v1.9.0. No package is required. Historical
sources remain read-only. Source copying, translation, and vendoring are excluded.
Targeted API/format breaks require traceable new contracts and migration guidance.
Preserve historical evidence and reassess only the affected prospective scope.

## Plattform- und Laufzeitvertrag / Platform and runtime contract

C# 15 / .NET 11 und SDK 11.0.101 bilden die derzeit beobachtete Projektbasis.
macOS ist primär für Entwicklung und Abnahme. Natives Windows und WSL2/Ubuntu
sind sekundäre Kompatibilitätsumgebungen. Jeder spätere Plan benennt genaue
OS-/Terminal-/Architektur-/Runtimeversionen und bindet Ergebnisse an Commit und
Binärartefakt. WSL belegt den geprüften Linuxpfad; daraus folgt keine Zusage für
alle eigenständigen Linux-Hosts.

C# 15 / .NET 11 with SDK 11.0.101 is the observed project baseline. macOS is
primary for development and acceptance. Native Windows and WSL2/Ubuntu provide
secondary compatibility evidence. Later plans name exact environment versions
and bind results to commit and binary. WSL proves the tested Linux path, not
every standalone Linux host.

Gezielte OS-Aufrufe werden begründet und in Plattformadaptern gekapselt.
Bufferlängen, Handle-Lebensdauer, Abbruch, Teilinitialisierung, Cleanup und
Fehlerausgaben erhalten explizite Verträge. Keine native tvision-Pflichtbibliothek
und keine erhöhten Rechte als Laufzeitvoraussetzung. Nicht unterstützte
Fähigkeiten erhalten ein verständliches Ergebnis und eine erreichbare Alternative.

Justify and encapsulate targeted OS calls in platform adapters. Specify buffer
sizes, handle lifetime, cancellation, partial initialization, cleanup, and errors.
No required native tvision library or elevated runtime privilege. Unsupported
capabilities need a clear outcome and accessible alternative.

## Sicherheit und Anwendbarkeit / Security applicability

| Standard | Anwendung DE | Application EN |
| --- | --- | --- |
| NIST SSDF, CWE Top 25 | Immer für Level 2; Eingabegrenzen, Interop, Fehler- und Reviewnachweise in plan.md/tasks.md. | Always apply at Level 2; record boundaries, interop, errors, and reviews in plan.md/tasks.md. |
| ISO 27001/27002 A.8.27/A.8.28, STRIDE, CAPEC | Architektur und sichere Entwicklung; native Aufrufe, Terminalsequenzen, Dateien und Deserialisierung im Bedrohungsmodell. | Secure architecture/coding; model native calls, terminal sequences, files, and deserialization. |
| SBOM | Für verteilbare Artefakte pro Release; dieser reine Entwurf erzeugt kein neues Runtime-Artefakt. | Required per distributable release; this draft creates no runtime artifact. |
| VEX | Bei bewerteten bekannten Schwachstellen; ohne konkrete Komponentenbewertung hier N/A. | Apply to evaluated known vulnerabilities; N/A here without such a component assessment. |
| AI-SBOM | N/A: KI ist Entwicklungswerkzeug, keine ausgelieferte KI-Runtime. | N/A: AI is a development tool, not a shipped AI runtime. |
| OWASP ASVS | N/A für lokale Terminalruntime ohne Web/API/HTTP/Auth-Dienst; bei Scopeänderung neu prüfen. | N/A to local runtime without web/API/HTTP/auth service; reassess scope changes. |
| SLSA, OpenSSF Scorecard | CI-/Release-Provenienz und öffentliche Abhängigkeiten prüfen; kein neuer Release in diesem Auftrag. | Review CI/release provenance and public dependencies; no release in this task. |
| OWASP SAMM, Cheat Sheets, Proactive Controls | Langfristige Pflege und konkrete sichere Implementierung berücksichtigen. | Consider ongoing maturity and concrete secure implementation guidance. |
| Zero Trust | N/A für den lokalen Frameworkkern ohne verteilten Produktbetrieb. | N/A to the local core without distributed product operation. |
| CRA/NIS2/AI Act/DORA | Bestehenden Anwendbarkeitsnachweis vor Lieferung neu bewerten; hier keine Rechts- oder Konformitätsfreigabe. | Reassess the existing applicability record before delivery; no legal or conformity approval here. |

Zugangsdaten gehören weder in Fixtures noch in Logs. Dateirechte bleiben minimal.
Die neue Reihe hebt keine offenen Security-Findings oder Assurance-Grenzen auf.
Secrets belong in neither fixtures nor logs. File permissions remain minimal.
The new series waives no open security findings or assurance boundaries.

## Barrierefreiheit und Zielgruppe / Accessibility and audience

Zielgruppe ab dem ersten Ausbildungsjahr: Fachinformatiker*innen sowie Kaufleute
für IT-System- und Digitalisierungsmanagement. Fachbegriffe werden beim ersten
Gebrauch erklärt; Spec-Kit-Erfahrung wird nicht vorausgesetzt. Deutsch zuerst,
Englisch danach, ungefähr CEFR B2. Abhängigkeiten und Zustände bleiben als Text
vollständig verständlich.

Audience starts in the first apprenticeship year across IT specialist and IT/
digital management occupations. Explain terms on first use; assume no Spec Kit
experience. German first, English second, about CEFR B2. Dependencies and state
remain fully understandable as text.

WCAG 2.2 AA soweit anwendbar: Tastatur und keine Fokusfalle (2.1.1/2.1.2),
Fokusreihenfolge/-sichtbarkeit/-Verdeckung (2.4.3/2.4.7/2.4.11), Kontrast
(1.4.3/1.4.11), semantische Beziehungen und Name/Rolle/Wert (1.3.1/4.1.2).
Terminal-/Screenreader-/Braille-Nachweise sind hostbezogen; semantische Tests
allein begründen keine volle AA-Konformität. Farbe ist nie alleiniger Träger.

Apply relevant WCAG 2.2 AA keyboard, focus, contrast, relationship, and
name/role/value criteria. Terminal/screen-reader/Braille evidence is host-specific;
semantic tests alone do not prove full AA conformance. Never rely on color alone.

## Prüf- und Nachweisvertrag / Checks and evidence contract

Spätere Codeänderungen prüfen `TuiVision.sln` mit Restore, Release-Build und
Release-Tests. Vor jedem Build/Test den vorgeschriebenen Buildzähler pflegen.
Coverlet mit `coverlet.runsettings`: mindestens 70 Prozent Line Coverage in
Core, Controls, Serialization, Compatibility und Drivers.Console, je Assembly.
XML-Konfiguration mit xmllint prüfen, soweit verfügbar. DocFX-Regeneration
erfordert den passenden Playwright-/axe-Smoke und textorientierten Reviewpfad.

Later code changes validate TuiVision.sln using restore, Release build and tests.
Maintain the required build counter before each build/test. Coverlet requires at
least 70 percent line coverage in each of the five gate assemblies. Validate the
XML configuration where xmllint is available. DocFX regeneration requires its
Playwright/axe smoke and text-oriented review.

Jede Etappe unterscheidet automatisierte Tests, reale Terminalbedienung, native
Plattformnachweise, Assistive-Technik-Prüfung und formale menschliche Abnahme.
Unbekannte oder nicht durchgeführte Ergebnisse werden als offen markiert.
Ein Featureabschluss benötigt den vollständigen completion-report gemäß Vorlage.

Each stage separates automated tests, real terminal interaction, native platform
evidence, assistive-technology checks, and formal human acceptance. Unknown or
unperformed results stay open. Feature completion requires the full template report.

## Pflichtfälle und Abnahme / Mandatory cases and acceptance

Jedes Abnahmekriterium ist ein Pflichtfall. Bei einer ausdrücklichen Bedingung
prüft das Team den zutreffenden Zweig und belegt die Entscheidung. Vor dem Test
sind Zielumgebung, Erwartung und Prüfmethode festzuhalten. Je Fall gibt es drei Ergebnisse.

- **Bestanden.** Das beobachtete Ergebnis entspricht der Erwartung. Ein Ersatzweg zählt nur, wenn der Vertrag ihn ausdrücklich erlaubt und die Prüfung erfolgreich war.
- **Fehlgeschlagen.** Eine Beobachtung widerspricht der Erwartung.
- **Offen.** Die Prüfung oder ein erforderlicher Beleg fehlt.

Nur bestandene Pflichtfälle erlauben die Abnahme. Ein Zwischenbericht dokumentiert
Lücken. Er öffnet keine Folgeetappe. Die verantwortliche Person hält die Entscheidung
mit den zugehörigen Prüfprotokollen fest. Eine Simulation ersetzt keinen geforderten
Lauf auf einem echten System. Abnahme allein startet keine Arbeit.

Every acceptance criterion is mandatory. For an explicit condition, verify the
applicable branch and record the reason. Define the environment, expectation
and method before testing. Mark each case **passed** for a matching observation,
**failed** for a mismatch or **open** for missing checks or evidence. An alternative
must be explicitly permitted and tested. Only passed mandatory cases allow
acceptance. Record the human decision and supporting evidence. Interim reports
cannot unlock successors. A simulation cannot replace a required host run.
Acceptance alone grants no execution authority.
