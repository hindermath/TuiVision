# Intake Authoring Governance – Anleitung

<!-- current-package: 0.3.17 -->

[English](user-guide.EN.md) · [Technische Referenz](../README.md)

**v0.3.17** · [Veröffentlichung](https://github.com/hindermath/spec-kit-preset-intake-authoring-governance/releases) · [Versionshinweise v0.3.17](release-0.3.17-validation.md) · [Früherer Nachweis v0.3.9](release-0.3.9-validation.md)

[Start](#start) · [Beispiel](#example) · [Begriffe](#terms) · [Rollen](#routing) · [Fehlerhilfe](#help) · [Quellen](#references)

<a id="start"></a>

## Erste Schritte

Erstelle aus einer Quelle einen klaren Arbeitsauftrag mit prüfbarem Ziel.

Ab dem ersten Ausbildungsjahr in allen vier IHK-IT-Berufen. Du brauchst keine Erfahrung mit Spec Kit. Ein Preset ergänzt dein Projekt um Vorlagen oder Regeln.

Für Fachinformatiker*innen (Anwendungsentwicklung, Systemintegration, Daten- und Prozessanalyse, Digitale Vernetzung), IT-System-Elektroniker*innen sowie Kaufleute für IT-System-Management und für Digitalisierungsmanagement.

Öffne den Hauptordner des mit Spec Kit eingerichteten Zielprojekts. Dort liegt `.specify`. Prüfe den Ordner mit `Get-Location` in PowerShell 7 oder `pwd` in Bash.

Prüfe zuerst die Installation mit den folgenden beiden Terminalbefehlen. Falls das Preset fehlt, lies die [Installationshinweise](../README.md#preset-start).

~~~text
specify preset info intake-authoring-governance
specify preset resolve intake-governance-config-template
~~~

`info` soll `intake-authoring-governance` in Version v0.3.17 zeigen. `resolve` zeigt, aus welcher Quelle die Vorlage stammt. Prüfe diese Quelle vor der Nutzung. Bei Abweichungen kläre zuerst das Projektprofil.

<a id="example"></a>

## Praxisbeispiel

Eine Notiz fordert einen Bestellimport. Ergänze ein Beispiel für eine fehlende Artikelnummer und das erwartete Ergebnis. Lass den Entwurf freigeben. Bewahre die Quittung zur Quelle auf.

Nenne eine Quelle, das Ziel und die Regeln für den Auftrag.

Beispiel für den Chat mit deinem KI-Assistenten. Ersetze Beispielpfade und nutze nur freigegebene Daten.

~~~text
$speckit-intake-create Erstelle einen Vorschlag für genau einen Intake aus planning/order-import-notes.md. Ziel und Receipt-Pfad nennen; vor dem Schreiben meine Freigabe einholen.
~~~

**Ergebnis prüfen**

Nach Freigabe und Ausführung müssen der Auftrag, die Quittung zur Quelle und die Statusmeldung zusammenpassen. Für die Umsetzung brauchst du eine eigene Freigabe.

Besprich offene Fragen. Hole vor Änderungen oder einer Lieferung die nötige Freigabe ein.

<a id="terms"></a>

## Begriffe und Nachweise

- **Intake:** Begrenzter Arbeitsauftrag vor der Feature-Planung.
- **Receipt:** Nachweis von Quelle, Ziel, Operation und Bindungen, keine Freigabe für Folgearbeit.
- **Tombstone:** Nachweis einer logischen Löschung statt unbemerktem Entfernen der Historie.

Eine Prüfsumme (Hash) hilft dir, Änderungen an einer Datei zu erkennen. Bewahre die ursprünglichen Belege auf. Wo diese Kürzel vorkommen, bedeutet `Applicable` „betrifft uns“, `N/A` „trifft aus diesem Grund nicht zu“ und `Open` „noch zu klären“. Halte bei offenen Fragen Zuständigkeit und nächsten Schritt fest.

<a id="routing"></a>

## Befehle und Rollen

Die Rolle beschreibt die Art der Aufgabe. Die Tabelle zeigt die Zuordnung in [model-routing.json](../model-routing.json).

| Befehl | Rolle |
|---|---|
| `speckit.intake-create` | `frontier-reasoning` |
| `speckit.intake-read` | `fast-mechanical` |
| `speckit.intake-update` | `frontier-reasoning` |
| `speckit.intake-delete` | `frontier-reasoning` |
| `speckit.intake-create-status` | `fast-mechanical` |

Die Installation wechselt kein Modell. Treffen mehrere Vorgaben zusammen, beachtet der autonome Ablauf die stärkste erforderliche Rolle. Die Priorität regelt die Reihenfolge der Vorlagen. Auch ein reiner Zugriffstest kann Kontingent verbrauchen und braucht eine eigene Freigabe.

Beispiel für das Zusammenspiel von Authoring 0.3.17, Review 0.2.12 und Sequencing 0.4.1. Das frühere Beispiel mit 0.3.10, 0.2.7 und 0.2.11 ist historisch. Die Versionsliste belegt keinen Feldtest.

<a id="help"></a>

## Fehlerhilfe

Bei einer geänderten Quelle zuerst die Ursache klären. Bewahre die alte Quittung auf. Prüfe, ob die benötigte Python-Version auch für den Aufruf aus PowerShell bereitsteht.

Fehlt ein Befehl, vergleiche die installierte Version mit der Paketbeschreibung. Frage bei Unklarheiten deine Betreuung. Lass die Prüfungen eingeschaltet.

Ziele sind verständliche Sprache auf CEFR B2 und die anwendbaren Kriterien der WCAG 2.2 AA. Prüfe die Tastaturbedienung und die Ausgabe mit einem Vorleseprogramm. Halte fest, was du noch nicht testen konntest.

<a id="references"></a>

## Quellen und Vorlagen

- [`intake-governance-config-template`](../templates/intake-governance-config-template.json)
- [`intake-governance-migration-journal-template`](../templates/intake-governance-migration-journal-template.json)
- [`intake-authoring-policy-template`](../templates/intake-authoring-policy-template.json)
- [`intake-authoring-receipt-template`](../templates/intake-authoring-receipt-template.json)
- [`intake-authoring-series-template`](../templates/intake-authoring-series-template.json)
- [`intake-authoring-operation-template`](../templates/intake-authoring-operation-template.json)
- [`intake-authoring-tombstone-template`](../templates/intake-authoring-tombstone-template.json)
- [`intake-authoring-intake-template`](../templates/intake-template.md)
- [`intake-authoring-profile-template`](../templates/project-profile-template.md)
- [`intake-authoring-runbook-template`](../templates/intake-authoring-runbook-template.md)
- [`intake-authoring-field-validation-summary`](../templates/field-validation-summary.md)

Wähle die Vorlage, die du für deine Aufgabe brauchst. Nutze vorhandene Belege, wenn sie passen. JSON-Feldnamen bleiben technische Bezeichner, keine zu übersetzenden Schlüssel.

- [Manifest und Voraussetzungen](../preset.yml)
- [Zuordnung der Befehle zu Rollen](../model-routing.json)
- [Dokumentationsumfang, Sichtung und Prüfgrenzen](documentation-closeout.md)

## Prüfbare Abnahmekriterien

Beschreibe je Bedienweg die nötige Laufzeit, Eingaben, Grenzen, beobachtbare Ergebnisse, Fehler und Korrekturschritte. Benenne Übergabeprodukte und prüfbare Abnahmekriterien mit Beispielen. Frage Einheiten, Genauigkeit und Rundung nur bei fachlichem Bedarf ab. Kläre fehlende Kriterien vor Freigabe. Die Vorbereitung mehrerer Lastenhefte erlaubt keinen Umsetzungsstart.

Voraussetzung · Aktion · erwartetes Ergebnis · Gegenprobe · Korrektur · Nachweis. Beispiel für einen Import mit Pflichtkennung: Eine leere Kennung ergibt einen Zeilenfehler. Nach Korrektur wird der Datensatz genau einmal übernommen.
