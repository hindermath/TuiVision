# Agent Parity Governance – Anleitung

<!-- current-package: 0.6.1 -->

[English](user-guide.EN.md) · [Technische Referenz](../README.md)

**v0.6.1** · [Veröffentlichung](https://github.com/hindermath/spec-kit-preset-agent-parity-governance/releases) · [Versionshinweise v0.6.1](release-0.6.1-validation.md) · [Früherer Nachweis v0.4.4](release-0.4.4-validation.md)

[Start](#start) · [Beispiel](#example) · [Begriffe](#terms) · [Rollen](#routing) · [Fehlerhilfe](#help) · [Quellen](#references)

<a id="start"></a>

## Erste Schritte

Prüfe, ob alle eingesetzten KI-Assistenten dieselben gemeinsamen Regeln erhalten.

Ab dem ersten Ausbildungsjahr in allen vier IHK-IT-Berufen. Du brauchst keine Erfahrung mit Spec Kit. Ein Preset ergänzt dein Projekt um Vorlagen oder Regeln.

Für Fachinformatiker*innen (Anwendungsentwicklung, Systemintegration, Daten- und Prozessanalyse, Digitale Vernetzung), IT-System-Elektroniker*innen sowie Kaufleute für IT-System-Management und für Digitalisierungsmanagement.

Öffne den Hauptordner des mit Spec Kit eingerichteten Zielprojekts. Dort liegt `.specify`. Prüfe den Ordner mit `Get-Location` in PowerShell 7 oder `pwd` in Bash.

Prüfe zuerst die Installation mit den folgenden beiden Terminalbefehlen. Falls das Preset fehlt, lies die [Installationshinweise](../README.md#preset-start).

~~~text
specify preset info agent-parity-governance
specify preset resolve agent-parity-checklist-template
~~~

`info` soll `agent-parity-governance` in Version v0.6.1 zeigen. `resolve` zeigt, aus welcher Quelle die Vorlage stammt. Prüfe diese Quelle vor der Nutzung. Bei Abweichungen kläre zuerst das Projektprofil.

<a id="example"></a>

## Praxisbeispiel

Kein Protokoll darf Kundennamen enthalten. Suche diese Vorgabe in der Vorlage und in den erzeugten Befehlen. Fehlt sie bei einem Assistenten, prüfe die Quelle und vergleiche nach der Korrektur erneut.

Nenne die Dateien, die deine KI-Assistenten lesen, und die geänderte Regel.

Beispiel für den Chat mit deinem KI-Assistenten. Ersetze Beispielpfade und nutze nur freigegebene Daten.

~~~text
Nutze agent-parity-checklist-template für unsere neue Logging-Regel. Plane docs/agent-governance/logging-parity.md und Updates nur für die deklarierten Agentenflächen. Beabsichtigte Unterschiede begründen.
~~~

**Ergebnis prüfen**

Vergleiche, was die Anweisungen bedeuten. Begründe absichtliche Unterschiede. Eine Installation gleicht vorhandene Dateien nicht automatisch ab.

Besprich offene Fragen. Hole vor Änderungen oder einer Lieferung die nötige Freigabe ein.

Prüfe für jede Änderung die Dokumentation zuerst bei der Planung und erneut am
endgültigen Diff. Ein Diff zeigt, was sich geändert hat. Folge vom Einstieg
allen betroffenen Verweisen bis zu Anleitungen, Beispielen, Vorlagen und
Sprachfassungen. Aktualisiere und prüfe sie gemeinsam mit der Änderung.
Verknüpfe beide Prüfungen mit genau einer Entscheidung je `changeId`.
Die [Dateiprüfung mit Beispiel](documentation-parity.md) vergleicht die
Anweisungen aller deklarierten Agenten und die erzeugten Befehle. Prüfe
anschließend selbst, ob der Inhalt fachlich stimmt.

<a id="terms"></a>

## Begriffe und Nachweise

- **Agentenfläche:** Datei mit Anweisungen für eine tatsächlich verwendete Agenten-Integration.
- **Atomare Änderung:** Zusammengehörige Regeländerungen gemeinsam prüfen und liefern.
- **Override:** Bewusste lokale Überschreibung; Wirkung und Unterschiede prüfen.

Eine Prüfsumme (Hash) hilft dir, Änderungen an einer Datei zu erkennen. Bewahre die ursprünglichen Belege auf. Wo diese Kürzel vorkommen, bedeutet `Applicable` „betrifft uns“, `N/A` „trifft aus diesem Grund nicht zu“ und `Open` „noch zu klären“. Halte bei offenen Fragen Zuständigkeit und nächsten Schritt fest.

<a id="routing"></a>

## Befehle und Rollen

Die Rolle beschreibt die Art der Aufgabe. Die Tabelle zeigt die Zuordnung in [model-routing.json](../model-routing.json).

| Befehl | Rolle |
|---|---|
| `speckit.specify` | `frontier-reasoning` |
| `speckit.plan` | `frontier-reasoning` |
| `speckit.tasks` | `frontier-reasoning` |

Die Installation wechselt kein Modell. Treffen mehrere Vorgaben zusammen, beachtet der autonome Ablauf die stärkste erforderliche Rolle. Die Priorität regelt die Reihenfolge der Vorlagen. Auch ein reiner Zugriffstest kann Kontingent verbrauchen und braucht eine eigene Freigabe.

<a id="help"></a>

## Fehlerhilfe

Prüfe nur die tatsächlich verwendeten Dateien. Halte gemeinsame Regeln frei von persönlichen Modelleinstellungen.

Fehlt ein Befehl, vergleiche die installierte Version mit der Paketbeschreibung. Frage bei Unklarheiten deine Betreuung. Lass die Prüfungen eingeschaltet.

Ziele sind verständliche Sprache auf CEFR B2 und die anwendbaren Kriterien der WCAG 2.2 AA. Prüfe die Tastaturbedienung und die Ausgabe mit einem Vorleseprogramm. Halte fest, was du noch nicht testen konntest.

<a id="references"></a>

## Quellen und Vorlagen

- [`agent-parity-checklist-template`](../templates/agent-parity-checklist-template.md)

Wähle die Vorlage, die du für deine Aufgabe brauchst. Nutze vorhandene Belege, wenn sie passen. JSON-Feldnamen bleiben technische Bezeichner, keine zu übersetzenden Schlüssel.

- [Manifest und Voraussetzungen](../preset.yml)
- [Zuordnung der Befehle zu Rollen](../model-routing.json)
- [Dokumentationsumfang, Sichtung und Prüfgrenzen](documentation-closeout.md)

## Befehlsgleichheit nach Installation

Prüfe nach Installation und Aktualisierung je aktiviertem Agenten den tatsächlich aufgelösten Befehl, Rollen, Vorlagen und Hilfe gegen die freigegebene Quelle. Erfasse fehlende Einträge und veraltete Inhalte getrennt vom Bedarf zur Neugenerierung. Sichere lokale Ergänzungen, prüfe die Vorschau und vergleiche nach genehmigter Neugenerierung erneut. Fehlende Beiträge, nicht ersetzte Platzhalter oder ein ungültiger Skriptpfad im erzeugten Befehl blockieren die Freigabe. Prüfe bei mehreren Quellen die vollständige Zusammensetzung. Erzeuge betroffene Ausgaben aus dieser geprüften Fassung neu.

Agent · Quelle und Version · aufgelöster Pfad · Soll/Ist · lokale Ergänzung · Maßnahme · Nachprüfung. Ist die Hilfe aktuell, die Vorlage aber veraltet, bleibt die Abweichung offen.
