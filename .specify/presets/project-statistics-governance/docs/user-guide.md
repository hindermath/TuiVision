# Project Statistics Governance – Anleitung

<!-- current-package: 0.1.8 -->

[English](user-guide.EN.md) · [Technische Referenz](../README.md)

**v0.1.8** · [Veröffentlichung](https://github.com/hindermath/spec-kit-preset-project-statistics-governance/releases) · [Versionshinweise v0.1.8](release-0.1.8-validation.md) · [Früherer Nachweis v0.1.2](release-0.1.2-validation.md)

[Start](#start) · [Beispiel](#example) · [Begriffe](#terms) · [Rollen](#routing) · [Fehlerhilfe](#help) · [Quellen](#references)

<a id="start"></a>

## Erste Schritte

Erkläre Projektzahlen anhand der Dateien und des geprüften Git-Stands.

Ab dem ersten Ausbildungsjahr in allen vier IHK-IT-Berufen. Du brauchst keine Erfahrung mit Spec Kit. Ein Preset ergänzt dein Projekt um Vorlagen oder Regeln.

Für Fachinformatiker*innen (Anwendungsentwicklung, Systemintegration, Daten- und Prozessanalyse, Digitale Vernetzung), IT-System-Elektroniker*innen sowie Kaufleute für IT-System-Management und für Digitalisierungsmanagement.

Öffne den Hauptordner des mit Spec Kit eingerichteten Zielprojekts. Dort liegt `.specify`. Prüfe den Ordner mit `Get-Location` in PowerShell 7 oder `pwd` in Bash.

Prüfe zuerst die Installation mit den folgenden beiden Terminalbefehlen. Falls das Preset fehlt, lies die [Installationshinweise](../README.md#preset-start).

~~~text
specify preset info project-statistics-governance
specify preset resolve project-statistics-contract
~~~

`info` soll `project-statistics-governance` in Version v0.1.8 zeigen. `resolve` zeigt, aus welcher Quelle die Vorlage stammt. Prüfe diese Quelle vor der Nutzung. Bei Abweichungen kläre zuerst das Projektprofil.

<a id="example"></a>

## Praxisbeispiel

Ein erzeugtes Handbuch verdoppelt die Zeilenzahl. Prüfe, welche Dateien gezählt wurden. Weise erzeugte Inhalte getrennt aus. Nutze die Zahlen niemals zur Bewertung von Lernenden.

Nenne den Projektordner, die Einstellungen und einen eigenen Pfad für den Bericht. Bewahre die bisherige Statistik auf.

Beispiel für den Chat mit deinem KI-Assistenten. Ersetze Beispielpfade und nutze nur freigegebene Daten.

~~~text
$speckit-statistics-status — vorhandene Messung, Quellenbindung und nächste Aktion prüfen. Keine Initialisierung, Messung oder Berichtsschreibung starten.
~~~

**Ergebnis prüfen**

Vergleiche den Git-Stand und die Einstellungen mit dem Bericht. Die Zahlen sagen nichts über die Qualität, Zeitersparnis oder den Lernerfolg aus.

Besprich offene Fragen. Hole vor Änderungen oder einer Lieferung die nötige Freigabe ein.

### Optionale Laufstatistik

Führe bei Bedarf eine eigene Liste nach dem
[Statistikvertrag](../templates/project-statistics-contract.md).
Beispiel mit zwei gestarteten Features einer Serie. Ein Worker schließt das
erste nach einer Wiederaufnahme in einer Kampagne ab. Das zweite stoppt
vor der Ausführung. Zähle zwei Starts, eine Ausführung, einen Abschluss.
Nur die Ausführung zählt zur Modussumme, hier einmal `parallel`.
Belasse das zweite Feature bei `started` und `unknown`.
Die Git-Auswertung läuft unabhängig weiter.

<a id="terms"></a>

## Begriffe und Nachweise

- **Provenienz:** Nachvollziehbare Herkunft von Git-Stand, Konfiguration und Werkzeugversion.
- **Snapshot:** Gebundener Messstand, keine automatisch aktuelle Live-Messung.
- **Referenzszenario:** Optionale Modellannahme, standardmäßig aus; keine gemessene Arbeitszeit.

Eine Prüfsumme (Hash) hilft dir, Änderungen an einer Datei zu erkennen. Bewahre die ursprünglichen Belege auf. Wo diese Kürzel vorkommen, bedeutet `Applicable` „betrifft uns“, `N/A` „trifft aus diesem Grund nicht zu“ und `Open` „noch zu klären“. Halte bei offenen Fragen Zuständigkeit und nächsten Schritt fest.

<a id="routing"></a>

## Befehle und Rollen

Die Rolle beschreibt die Art der Aufgabe. Die Tabelle zeigt die Zuordnung in [model-routing.json](../model-routing.json).

| Befehl | Rolle |
|---|---|
| `speckit.statistics-init` | `frontier-reasoning` |
| `speckit.statistics-status` | `fast-mechanical` |
| `speckit.statistics-update` | `frontier-reasoning` |

Die Installation wechselt kein Modell. Treffen mehrere Vorgaben zusammen, beachtet der autonome Ablauf die stärkste erforderliche Rolle. Die Priorität regelt die Reihenfolge der Vorlagen. Auch ein reiner Zugriffstest kann Kontingent verbrauchen und braucht eine eigene Freigabe.

<a id="help"></a>

## Fehlerhilfe

Prüfe bei einer fehlenden Prüfsumme oder unvollständiger Git-Geschichte die Quelle. Unterscheide das Messformat, die Paketversion und den früheren Test von v0.1.0.

Fehlt ein Befehl, vergleiche die installierte Version mit der Paketbeschreibung. Frage bei Unklarheiten deine Betreuung. Lass die Prüfungen eingeschaltet.

Ziele sind verständliche Sprache auf CEFR B2 und die anwendbaren Kriterien der WCAG 2.2 AA. Prüfe die Tastaturbedienung und die Ausgabe mit einem Vorleseprogramm. Halte fest, was du noch nicht testen konntest.

<a id="references"></a>

## Quellen und Vorlagen

- [`project-statistics-contract`](../templates/project-statistics-contract.md)

Wähle die Vorlage, die du für deine Aufgabe brauchst. Nutze vorhandene Belege, wenn sie passen. JSON-Feldnamen bleiben technische Bezeichner, keine zu übersetzenden Schlüssel.

- [Manifest und Voraussetzungen](../preset.yml)
- [Zuordnung der Befehle zu Rollen](../model-routing.json)
- [Dokumentationsumfang, Sichtung und Prüfgrenzen](documentation-closeout.md)
