# Intake Review Governance – Anleitung

<!-- current-package: 0.2.12 -->

[English](user-guide.EN.md) · [Technische Referenz](../README.md)

**v0.2.12** · [Veröffentlichung](https://github.com/hindermath/spec-kit-preset-intake-review-governance/releases) · [Versionshinweise v0.2.12](release-0.2.12-validation.md) · [Früherer Nachweis v0.2.6](release-0.2.6-validation.md)

[Start](#start) · [Beispiel](#example) · [Begriffe](#terms) · [Rollen](#routing) · [Fehlerhilfe](#help) · [Quellen](#references)

<a id="start"></a>

## Erste Schritte

Finde Lücken und Widersprüche im Auftrag vor der Umsetzung.

Ab dem ersten Ausbildungsjahr in allen vier IHK-IT-Berufen. Du brauchst keine Erfahrung mit Spec Kit. Ein Preset ergänzt dein Projekt um Vorlagen oder Regeln.

Für Fachinformatiker*innen (Anwendungsentwicklung, Systemintegration, Daten- und Prozessanalyse, Digitale Vernetzung), IT-System-Elektroniker*innen sowie Kaufleute für IT-System-Management und für Digitalisierungsmanagement.

Öffne den Hauptordner des mit Spec Kit eingerichteten Zielprojekts. Dort liegt `.specify`. Prüfe den Ordner mit `Get-Location` in PowerShell 7 oder `pwd` in Bash.

Prüfe zuerst die Installation mit den folgenden beiden Terminalbefehlen. Falls das Preset fehlt, lies die [Installationshinweise](../README.md#preset-start).

~~~text
specify preset info intake-review-governance
specify preset resolve intake-review-policy-template
~~~

`info` soll `intake-review-governance` in Version v0.2.12 zeigen. `resolve` zeigt, aus welcher Quelle die Vorlage stammt. Prüfe diese Quelle vor der Nutzung. Bei Abweichungen kläre zuerst das Projektprofil.

<a id="example"></a>

## Praxisbeispiel

Laut Anleitung soll der Import bei einem Fehler abbrechen. Im Beispiel überspringt er die Zeile. Nenne beide Stellen und frage nach der gewünschten Regel. Lass den Auftrag bis zur Klärung unverändert.

Prüfst du einen Auftrag (Single), eine Serie (Series) oder mehrere Arbeitsabläufe (Campaign)? Nenne die Richtlinie und einen eigenen Ordner für den Bericht.

Beispiel für den Chat mit deinem KI-Assistenten. Ersetze Beispielpfade und nutze nur freigegebene Daten.

~~~text
$speckit-intake-review Prüfe intakes/order-import-validation.md als Single. Intake unverändert lassen, Result und Report außerhalb ablegen und offene Befunde benennen.
~~~

**Ergebnis prüfen**

Der Bericht erklärt die Befunde und nennt den geprüften Stand. Für eine Korrektur brauchst du einen eigenen Auftrag und eine erneute vollständige Prüfung. `Ready` startet keine Arbeit.

Besprich offene Fragen. Hole vor Änderungen oder einer Lieferung die nötige Freigabe ein.

<a id="terms"></a>

## Begriffe und Nachweise

- **Read-only Review:** Ziel-Intake bleibt unverändert; Review-Ergebnisse dürfen an den vereinbarten anderen Orten entstehen.
- **Frische:** Ergebnis passt noch zu den tatsächlich gebundenen Quellen.
- **Ready:** Prüfergebnis, keine automatische Ausführungs- oder Liefererlaubnis.

Eine Prüfsumme (Hash) hilft dir, Änderungen an einer Datei zu erkennen. Bewahre die ursprünglichen Belege auf. Wo diese Kürzel vorkommen, bedeutet `Applicable` „betrifft uns“, `N/A` „trifft aus diesem Grund nicht zu“ und `Open` „noch zu klären“. Halte bei offenen Fragen Zuständigkeit und nächsten Schritt fest.

<a id="routing"></a>

## Befehle und Rollen

Die Rolle beschreibt die Art der Aufgabe. Die Tabelle zeigt die Zuordnung in [model-routing.json](../model-routing.json).

| Befehl | Rolle |
|---|---|
| `speckit.intake-review` | `frontier-reasoning` |
| `speckit.intake-repair` | `frontier-reasoning` |
| `speckit.intake-review-status` | `fast-mechanical` |

Die Installation wechselt kein Modell. Treffen mehrere Vorgaben zusammen, beachtet der autonome Ablauf die stärkste erforderliche Rolle. Die Priorität regelt die Reihenfolge der Vorlagen. Auch ein reiner Zugriffstest kann Kontingent verbrauchen und braucht eine eigene Freigabe.

Beispiel für das Zusammenspiel von Authoring 0.3.17, Review 0.2.12 und Sequencing 0.4.1. Das frühere Beispiel mit 0.3.10, 0.2.7 und 0.2.11 ist historisch. Die Versionsliste belegt keinen Feldtest.

<a id="help"></a>

## Fehlerhilfe

Kläre, was sich seit der letzten Prüfung geändert hat. Über offene Risiken entscheidet ein Mensch. Fordere fehlende Berichte an.

Fehlt ein Befehl, vergleiche die installierte Version mit der Paketbeschreibung. Frage bei Unklarheiten deine Betreuung. Lass die Prüfungen eingeschaltet.

Ziele sind verständliche Sprache auf CEFR B2 und die anwendbaren Kriterien der WCAG 2.2 AA. Prüfe die Tastaturbedienung und die Ausgabe mit einem Vorleseprogramm. Halte fest, was du noch nicht testen konntest.

<a id="references"></a>

## Quellen und Vorlagen

- [`intake-review-policy-template`](../templates/intake-review-policy-template.json)
- [`intake-review-request-template`](../templates/intake-review-request-template.json)
- [`intake-review-result-template`](../templates/intake-review-result-template.json)
- [`intake-review-report-template`](../templates/intake-review-report-template.md)
- [`intake-review-checklist-template`](../templates/intake-review-checklist-template.md)
- [`intake-review-runbook-template`](../templates/intake-review-runbook-template.md)
- [`intake-review-field-validation-summary`](../templates/field-validation-summary.md)

Wähle die Vorlage, die du für deine Aufgabe brauchst. Nutze vorhandene Belege, wenn sie passen. JSON-Feldnamen bleiben technische Bezeichner, keine zu übersetzenden Schlüssel.

- [Manifest und Voraussetzungen](../preset.yml)
- [Zuordnung der Befehle zu Rollen](../model-routing.json)
- [Dokumentationsumfang, Sichtung und Prüfgrenzen](documentation-closeout.md)

## Konsistenz zwischen Schnittstellen

Vergleiche pro Anforderung die Voraussetzungen, Grenzwerte, erwarteten Ergebnisse und Korrekturschritte aller betroffenen Schnittstellen. Belege Widersprüche mit beiden Fundstellen. Fehlt ein prüfbares Abnahmekriterium oder ist ein Unterschied ungeklärt, fordere eine fachliche Entscheidung an. Lege keine Regel selbst fest.

Anforderung · Schnittstelle · Eingabe · Soll · Fehler · Wiederholung · Fundstellen · Entscheidung. Schließt ein Weg die Grenze ein und der andere sie aus, ist vor der Freigabe zu klären, ob der Unterschied gewollt ist.
