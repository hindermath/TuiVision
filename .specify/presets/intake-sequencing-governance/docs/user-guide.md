# Intake Sequencing Governance – Anleitung

<!-- current-package: 0.4.1 -->

[English](user-guide.EN.md) · [Technische Referenz](../README.md)

**v0.4.1** · [Veröffentlichung](https://github.com/hindermath/spec-kit-preset-intake-sequencing-governance/releases) · [Versionshinweise v0.4.1](release-0.4.1-validation.md) · [Früherer Nachweis v0.2.10](release-0.2.10-validation.md)

[Start](#start) · [Beispiel](#example) · [Begriffe](#terms) · [Rollen](#routing) · [Fehlerhilfe](#help) · [Quellen](#references)

<a id="start"></a>

## Erste Schritte

Ordne mehrere Aufträge danach, welche Ergebnisse sie voneinander brauchen.

Ab dem ersten Ausbildungsjahr in allen vier IHK-IT-Berufen. Du brauchst keine Erfahrung mit Spec Kit. Ein Preset ergänzt dein Projekt um Vorlagen oder Regeln.

Für Fachinformatiker*innen (Anwendungsentwicklung, Systemintegration, Daten- und Prozessanalyse, Digitale Vernetzung), IT-System-Elektroniker*innen sowie Kaufleute für IT-System-Management und für Digitalisierungsmanagement.

Öffne den Hauptordner des mit Spec Kit eingerichteten Zielprojekts. Dort liegt `.specify`. Prüfe den Ordner mit `Get-Location` in PowerShell 7 oder `pwd` in Bash.

Prüfe zuerst die Installation mit den folgenden beiden Terminalbefehlen. Falls das Preset fehlt, lies die [Installationshinweise](../README.md#preset-start).

~~~text
specify preset info intake-sequencing-governance
specify preset resolve intake-series-policy-template
~~~

`info` soll `intake-sequencing-governance` in Version v0.4.1 zeigen. `resolve` zeigt, aus welcher Quelle die Vorlage stammt. Prüfe diese Quelle vor der Nutzung. Bei Abweichungen kläre zuerst das Projektprofil.

<a id="example"></a>

## Praxisbeispiel

Auftrag A prüft Artikelnummern. Auftrag B übernimmt nur geprüfte Zeilen. Begründe die Reihenfolge A vor B. Fehlt das bestätigte Ergebnis von A, warte mit B.

Benenne beide Arbeitsaufträge (Intakes) und erkläre, warum B das Ergebnis von A braucht.

Beispiel für den Chat mit deinem KI-Assistenten. Ersetze Beispielpfade und nutze nur freigegebene Daten.

~~~text
$speckit-intake-series-create Schlage genau eine Serie A vor B vor. Abhängigkeit begründen und vor Erstellung freigeben lassen; danach Status und Next nur berichten.
~~~

**Ergebnis prüfen**

Vergleiche die Liste der Aufträge mit der maschinenlesbaren Beschreibung und der Quittung. `next` nennt mögliche Schritte oder Hindernisse. Es startet keine Arbeit.

Besprich offene Fragen. Hole vor Änderungen oder einer Lieferung die nötige Freigabe ein.

<a id="terms"></a>

## Begriffe und Nachweise

- **DAG:** Gerichteter Abhängigkeitsgraph ohne Kreis: ein Ziel kann nicht sein eigener Vorgänger werden.
- **Eligible:** Nach Serienregeln startfähig; noch keine Ausführungsfreigabe.
- **Idle:** Gültiger leerer Zustand ohne eigene aktive Ziele, keine Einladung für erfundene Platzhalter.

Eine Prüfsumme (Hash) hilft dir, Änderungen an einer Datei zu erkennen. Bewahre die ursprünglichen Belege auf. Wo diese Kürzel vorkommen, bedeutet `Applicable` „betrifft uns“, `N/A` „trifft aus diesem Grund nicht zu“ und `Open` „noch zu klären“. Halte bei offenen Fragen Zuständigkeit und nächsten Schritt fest.

<a id="routing"></a>

## Befehle und Rollen

Die Rolle beschreibt die Art der Aufgabe. Die Tabelle zeigt die Zuordnung in [model-routing.json](../model-routing.json).

| Befehl | Rolle |
|---|---|
| `speckit.intake-series-create` | `frontier-reasoning` |
| `speckit.intake-series-read` | `fast-mechanical` |
| `speckit.intake-series-update` | `frontier-reasoning` |
| `speckit.intake-series-delete` | `frontier-reasoning` |
| `speckit.intake-series-status` | `fast-mechanical` |
| `speckit.intake-series-next` | `fast-mechanical` |

Die Installation wechselt kein Modell. Treffen mehrere Vorgaben zusammen, beachtet der autonome Ablauf die stärkste erforderliche Rolle. Die Priorität regelt die Reihenfolge der Vorlagen. Auch ein reiner Zugriffstest kann Kontingent verbrauchen und braucht eine eigene Freigabe.

Beispiel für das Zusammenspiel von Authoring 0.3.17, Review 0.2.12 und Sequencing 0.4.1. Das frühere Beispiel mit 0.3.10, 0.2.7 und 0.2.11 ist historisch. Die Versionsliste belegt keinen Feldtest.

<a id="help"></a>

## Fehlerhilfe

Bei `RIG017` prüfe Status und Ablageort. Hole vor Änderungen eine Freigabe ein. Kläre, ob eine Reihenfolge zwingend oder nur empfohlen ist.

Fehlt ein Befehl, vergleiche die installierte Version mit der Paketbeschreibung. Frage bei Unklarheiten deine Betreuung. Lass die Prüfungen eingeschaltet.

Ziele sind verständliche Sprache auf CEFR B2 und die anwendbaren Kriterien der WCAG 2.2 AA. Prüfe die Tastaturbedienung und die Ausgabe mit einem Vorleseprogramm. Halte fest, was du noch nicht testen konntest.

<a id="references"></a>

## Quellen und Vorlagen

- [`intake-series-policy-template`](../templates/intake-series-policy-template.json)
- [`intake-series-manifest-template`](../templates/intake-series-manifest-template.json)
- [`intake-series-idle-manifest-template`](../templates/intake-series-idle-manifest-template.json)
- [`intake-series-receipt-template`](../templates/intake-series-receipt-template.json)
- [`intake-series-operation-template`](../templates/intake-series-operation-template.json)
- [`intake-series-tombstone-template`](../templates/intake-series-tombstone-template.json)
- [`intake-series-order-template`](../templates/intake-series-order-template.md)
- [`intake-series-checklist-template`](../templates/intake-series-checklist-template.md)
- [`intake-series-runbook-template`](../templates/intake-series-runbook-template.md)
- [`intake-series-field-validation-summary`](../templates/field-validation-summary.md)

Wähle die Vorlage, die du für deine Aufgabe brauchst. Nutze vorhandene Belege, wenn sie passen. JSON-Feldnamen bleiben technische Bezeichner, keine zu übersetzenden Schlüssel.

- [Manifest und Voraussetzungen](../preset.yml)
- [Zuordnung der Befehle zu Rollen](../model-routing.json)
- [Dokumentationsumfang, Sichtung und Prüfgrenzen](documentation-closeout.md)

## Geprüfte Vorgängerergebnisse

Prüfe vor jedem Wechsel und nach Unterbrechungen erneut die freigegebene Reihenfolge, verbindliche Vorgänger und Ergebnisse. Für geprüfte Übergaben im Manifest requireHandoffs auf true setzen. Binde je abgeschlossenem Ziel eine eigene Ergebnisdatei mit handoffPath relativ zum Repository und handoffSha256 über die Originalbytes. Bei ISG010 anhalten. Die Anzeige des nächsten Ziels erteilt keine Startfreigabe.

Auftrag · Repository · Feature · Versuch · Eingabestand · eingesetzte Werkzeuge · Ergebnis · Prüfsumme. Ohne Pflichtmodus bleiben bisherige Manifeste gültig. Angegebene Paare werden immer geprüft. Nach Änderung neue Freigabe einholen, alte Versuche getrennt erhalten. Archivprüfung prüft nur die Struktur der Übergabe.

DE: Für bestehende Serien erst alle abgeschlossenen Ergebnisse prüfen und binden, dann den Pflichtmodus und die geänderte Fassung freigeben. Ein Hashvergleich belegt die Dateigleichheit. Die fachliche Freigabe und die Bindung der Manifestfassung sind getrennt zu prüfen.

EN: For existing series verify and bind every completed output before approving the new revision with required handoffs. Hashes establish file equality. Verify domain approval and the approved manifest revision separately.

```json
{
  "handoffPath": "outputs/import.csv",
  "handoffSha256": "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"
}
```

DE: Beispiel für die drei Bytes `abc` ohne Zeilenende. Die beiden Felder stehen am abgeschlossenen Ziel, `requireHandoffs` am Manifest.

EN: Example for the three bytes `abc` without a newline. Both fields belong to the completed target, `requireHandoffs` to the manifest.
