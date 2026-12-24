# Übernahme der tvision-Regeln / Adoption of the tvision rules

## Stand und Umfang / Status and scope

Die Konstitution 1.21.0 gilt. Die übrigen 23 Zieldateien aus dem
[Änderungssatz](../../specs/intake-authoring-operations/0dc67322-b03f-406b-8234-4ac8a6fd6f32/governance-bindings.json)
sind lokal übernommen. Die acht Lastenhefte TVR01 bis TVR08 bleiben gesperrte
Entwürfe. Der [Serienvorschlag](../../specs/intake-authoring-operations/0dc67322-b03f-406b-8234-4ac8a6fd6f32/series-proposal.json)
enthält keine Freigabe zur Veröffentlichung oder Umsetzung.

Constitution 1.21.0 is in effect. The other 23 files in the linked change set
have been applied locally. All eight intakes remain blocked drafts. The series
proposal grants no authority to publish or implement them.

20 Dateien stimmen bytegenau mit den Vorlagen überein. Drei Vorlagen gingen
von einer schon veröffentlichten Serie aus. Für diese drei gilt bis zur
gesonderten Freigabe der folgende Stand.

Twenty files match the candidates byte for byte. Three candidates assumed a
published series. These three files reflect the following state until separate
approval.

| Datei / File | Übernahme DE | Adoption EN |
| --- | --- | --- |
| [Konfiguration / Configuration](../../requirements/intake-governance-config.json) | `pendingSeries` bindet den Vorschlag über eine Prüfsumme. Das bisherige Verzeichnis der zehn abgeschlossenen Aufträge bleibt ausgewählt. | A checksum binds the proposal to `pendingSeries`. The previous list of ten completed items remains selected. |
| [Pflichtenheft / Requirements index](../../Pflichtenheft.md) | Als Nächstes sind die Entwürfe zu prüfen. Es gibt keinen ausführbaren Serienauftrag. | Review the drafts next. No series item can run. |
| [Reihenfolge / Order](../../Lastenheft_Abarbeitungsreihenfolge.md) | Die Links führen zu den Entwürfen. Der frühere Folgeauftrag zu den Nachweisen bleibt offen und nachrangig. | Links lead to the drafts. The earlier evidence task remains open at lower priority. |

Die fünf Agentendateien enthalten denselben Abschnitt `tvision-alignment`.
Die bestehende Quellenregel verwendet in Gemini eine andere Listenform und in
den beiden Copilot-Dateien eine Kurzfassung bzw. eine Liste mit fünf Rollen.
Für alle gilt dasselbe [Konformitätsprofil](../architecture/tvision-conformance-profile.md).

All five agent files share the same alignment section. Gemini uses a different
list style for the source policy. The two Copilot files use a summary and a
five-role list respectively. The same conformance profile applies to all five.

## Gemeinsame Prüfung / Combined checks

- Status und Review der Konstitution bestanden in PowerShell und Bash.
  Beide Konstitutionsdateien sind identisch. Alle 15 Presets entsprechen der
  Installationsmatrix. Die Quellenprüfung bestand für 13 Bereiche. Sie wies
  16 fehlerhafte Fälle und zusätzlich zehn Änderungen am Profil zurück.
- Der Abgleich erfasste 167 historische Anforderungen. Für die zwölf
  Erstellungsbelege wurden beide Shells verwendet. Zehn Belege wurden mit der
  ursprünglichen Quellenregel in einer getrennten Kopie geprüft. Die 63 im
  Entwurfspaket aufgeführten Prüfsummen stimmen. Die Prüfungen wiesen zehn
  Änderungen am gesperrten Zustand und 19 weitere ungültige Serienfälle zurück.
- Der Release-Build von `TuiVision.sln` und alle 1.074 Tests bestanden in
  einer lokalen Kopie. Die Wiederherstellung lief ohne NuGet-Audit. Es gab
  keinen Lauf auf GitHub, keine neue Messung der Testabdeckung und keine
  Abnahme von Produktverhalten oder Zielplattformen.

- Constitution status and review passed in PowerShell and Bash. Both copies
  match. All 15 presets match the installation matrix. The source check passed
  for 13 areas and rejected 16 invalid cases plus ten profile changes.
- Reconciliation covered 167 historical requirements. Both shells checked
  twelve creation receipts, ten of them against the original source policy
  in an isolated copy. All 63 package checksums match. Tests rejected ten
  changes to the blocked state and 19 other invalid series cases.
- The Release build and all 1,074 tests passed in a local copy. Restore ran
  without NuGet audit. No hosted workflow, coverage measurement, product
  acceptance or platform acceptance took place.

## Grenzen / Boundaries

NIST SSDF und CWE Top 25 gelten für die Prüfskripte. Die Prüfungen begrenzen
Dateipfade, prüfen Prüfsummen und trennen lesenden Zugriff von Schreibtests
in temporären Kopien. Die [Anwendbarkeit weiterer Standards](../../specs/intake-authoring-operations/0dc67322-b03f-406b-8234-4ac8a6fd6f32/common-contract.md)
bleibt maßgeblich. Für diesen Schritt sind Dienstprüfung, neue Liefernachweise
und KI-Komponenten nicht anwendbar, da kein Dienst, Paket oder KI-System
ausgeliefert wurde. Für WCAG 2.2 AA wurden Überschriften, Linkziele und
textliche Statusangaben geprüft. DocFX wurde nicht neu erzeugt. Eine Prüfung
mit assistiver Technik steht aus.

NIST SSDF and CWE Top 25 apply to validation scripts. Checks restrict paths,
verify checksums and separate read access from write tests in temporary copies.
The linked applicability assessment covers the other standards. Service checks,
new release evidence and AI component checks are not applicable because this
step ships no service, package or AI system. WCAG 2.2 AA checks covered headings,
link targets and status text. DocFX was not rebuilt. Assistive technology
testing remains open.
