# Model Routing Governance – Anleitung

<!-- current-package: 0.3.2 -->

[English](user-guide.EN.md) · [Technische Referenz](../README.md)

**v0.3.2** · [Veröffentlichung](https://github.com/hindermath/spec-kit-preset-model-routing-governance/releases) · [Versionshinweise v0.3.2](release-0.3.2-validation.md) · [Früherer Nachweis v0.1.6](release-0.1.6-validation.md)

[Start](#start) · [Beispiel](#example) · [Begriffe](#terms) · [Rollen](#routing) · [Fehlerhilfe](#help) · [Quellen](#references)

<a id="start"></a>

## Erste Schritte

Kläre, welche Aufgabe ein Modell übernehmen soll und ob der Zugriff geprüft ist.

Ab dem ersten Ausbildungsjahr in allen vier IHK-IT-Berufen. Du brauchst keine Erfahrung mit Spec Kit. Ein Preset ergänzt dein Projekt um Vorlagen oder Regeln.

Für Fachinformatiker*innen (Anwendungsentwicklung, Systemintegration, Daten- und Prozessanalyse, Digitale Vernetzung), IT-System-Elektroniker*innen sowie Kaufleute für IT-System-Management und für Digitalisierungsmanagement.

Öffne den Hauptordner des mit Spec Kit eingerichteten Zielprojekts. Dort liegt `.specify`. Prüfe den Ordner mit `Get-Location` in PowerShell 7 oder `pwd` in Bash.

Prüfe zuerst die Installation mit den folgenden beiden Terminalbefehlen. Falls das Preset fehlt, lies die [Installationshinweise](../README.md#preset-start).

~~~text
specify preset info model-routing-governance
specify preset resolve model-routing-policy-template
~~~

`info` soll `model-routing-governance` in Version v0.3.2 zeigen. `resolve` zeigt, aus welcher Quelle die Vorlage stammt. Prüfe diese Quelle vor der Nutzung. Bei Abweichungen kläre zuerst das Projektprofil.

<a id="example"></a>

## Praxisbeispiel

Das Profil nennt ein Modell für die Prüfung. `NotChecked` lässt den Zugriff offen. Halte das fest und vereinbare bei Bedarf einen eigenen Zugriffstest. Eine Anmeldung allein belegt den Zugriff auf dieses Modell noch nicht.

Nenne den verwendeten KI-Assistenten. Entscheide, ob du die Einstellungen nur ansehen oder später auch aktualisieren möchtest.

Beispiel für den Chat mit deinem KI-Assistenten. Ersetze Beispielpfade und nutze nur freigegebene Daten.

~~~text
$speckit-model-routing-status — nur vorhandene Bindung und gemeldete Grenzen erklären; keine Modelle aufrufen, kein Refresh und kein Anbieterwechsel.
~~~

**Ergebnis prüfen**

Die Anzeige nennt den Stand oder ein Hindernis und den nächsten Schritt. Für Claude, Copilot und OpenCode gelten die [Voraussetzungen der Adapter](automatic-discovery.md).

Besprich offene Fragen. Hole vor Änderungen oder einer Lieferung die nötige Freigabe ein.

<a id="terms"></a>

## Begriffe und Nachweise

- **Harness:** Lokale Agenten-Integration; Anmeldung und Verfügbarkeit sind kein Qualitätsnachweis.
- **Routing-Rolle:** Aufgabenklasse, keine bestimmte Modell-ID und keine Freigabe.
- **Preflight:** Vorprüfung vor Ausführung; eine Modellprobe kann Kontingent verbrauchen, auch wenn sie keine Projektdateien ändert.

Eine Prüfsumme (Hash) hilft dir, Änderungen an einer Datei zu erkennen. Bewahre die ursprünglichen Belege auf. Wo diese Kürzel vorkommen, bedeutet `Applicable` „betrifft uns“, `N/A` „trifft aus diesem Grund nicht zu“ und `Open` „noch zu klären“. Halte bei offenen Fragen Zuständigkeit und nächsten Schritt fest.

<a id="routing"></a>

## Befehle und Rollen

Die Rolle beschreibt die Art der Aufgabe. Die Tabelle zeigt die Zuordnung in [model-routing.json](../model-routing.json).

| Befehl | Rolle |
|---|---|
| `speckit.model-routing-status` | `fast-mechanical` |
| `speckit.model-routing-refresh` | `frontier-reasoning` |

Die Installation wechselt kein Modell. Treffen mehrere Vorgaben zusammen, beachtet der autonome Ablauf die stärkste erforderliche Rolle. Die Priorität regelt die Reihenfolge der Vorlagen. Auch ein reiner Zugriffstest kann Kontingent verbrauchen und braucht eine eigene Freigabe.

<a id="help"></a>

## Fehlerhilfe

Nenne bei Claude und Copilot den Zugang zur Programmierschnittstelle. OpenCode braucht einen laufenden lokalen Dienst mit verbundenem Anbieter. Bei unklarer Auswahl lies die [Hilfe für Adapter](automatic-discovery.md).

Fehlt ein Befehl, vergleiche die installierte Version mit der Paketbeschreibung. Frage bei Unklarheiten deine Betreuung. Lass die Prüfungen eingeschaltet.

Ziele sind verständliche Sprache auf CEFR B2 und die anwendbaren Kriterien der WCAG 2.2 AA. Prüfe die Tastaturbedienung und die Ausgabe mit einem Vorleseprogramm. Halte fest, was du noch nicht testen konntest.

<a id="references"></a>

## Quellen und Vorlagen

- [`model-routing-policy-template`](../templates/model-routing-policy-template.json)
- [`model-routing-profiles-template`](../templates/model-routing-profiles-template.json)

Wähle die Vorlage, die du für deine Aufgabe brauchst. Nutze vorhandene Belege, wenn sie passen. JSON-Feldnamen bleiben technische Bezeichner, keine zu übersetzenden Schlüssel.

- [Manifest und Voraussetzungen](../preset.yml)
- [Zuordnung der Befehle zu Rollen](../model-routing.json)
- [Dokumentationsumfang, Sichtung und Prüfgrenzen](documentation-closeout.md)

## Konfiguration und Zugriffsnachweis

Unterscheide im Feld accessEvidence Profil, Rollenbindung, Anmeldung und tatsächlichen Zugriff. Status und Aktualisierung stellen keine Modellanfrage. NotChecked belegt keinen Zugriff. Prüfe bei Bedarf nur mit gesonderter Freigabe die konkrete Rolle und das Modell im aktuellen Kontext. Halte bei abweichender Bindung, verweigertem Zugriff oder nicht erreichbarem Dienst an und dokumentiere die Ursache ohne Zugangsdaten.

Eine erfolgreiche Anmeldung belegt keinen Modellzugriff. Vermerke bei kostenpflichtigen Anfragen Umfang und Freigabe vorab. Nach einem Bindungswechsel ist ein alter Nachweis ungültig.

DE: `profile` übernimmt den bisherigen Status. Nur bei `Aligned` gilt die lokale Rollenbindung als abgeglichen. In allen anderen Fällen bleibt `roleBinding` auf `Unverified`. `authentication` und `modelAccess` bleiben im lokalen Bericht `NotChecked`. Die bisherigen Exitcodes bleiben erhalten.

EN: `profile` mirrors the existing status. Only `Aligned` confirms local role mapping. Otherwise `roleBinding` is `Unverified`. Local `authentication` and `modelAccess` remain `NotChecked`. Exit codes are unchanged.
