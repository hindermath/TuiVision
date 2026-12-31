# Cross-Platform Governance – Anleitung

<!-- current-package: 0.2.9 -->

[English](user-guide.EN.md) · [Technische Referenz](../README.md)

**v0.2.9** · [Veröffentlichung](https://github.com/hindermath/spec-kit-preset-cross-platform-governance/releases) · [Versionshinweise v0.2.9](release-0.2.9-validation.md) · [Früherer Nachweis v0.2.4](release-0.2.4-validation.md)

[Start](#start) · [Beispiel](#example) · [Begriffe](#terms) · [Rollen](#routing) · [Fehlerhilfe](#help) · [Quellen](#references)

<a id="start"></a>

## Erste Schritte

Vergleiche, wie sich dieselbe Aufgabe auf verschiedenen Betriebssystemen verhält.

Ab dem ersten Ausbildungsjahr in allen vier IHK-IT-Berufen. Du brauchst keine Erfahrung mit Spec Kit. Ein Preset ergänzt dein Projekt um Vorlagen oder Regeln.

Für Fachinformatiker*innen (Anwendungsentwicklung, Systemintegration, Daten- und Prozessanalyse, Digitale Vernetzung), IT-System-Elektroniker*innen sowie Kaufleute für IT-System-Management und für Digitalisierungsmanagement.

Öffne den Hauptordner des mit Spec Kit eingerichteten Zielprojekts. Dort liegt `.specify`. Prüfe den Ordner mit `Get-Location` in PowerShell 7 oder `pwd` in Bash.

Prüfe zuerst die Installation mit den folgenden beiden Terminalbefehlen. Falls das Preset fehlt, lies die [Installationshinweise](../README.md#preset-start).

~~~text
specify preset info cross-platform-governance
specify preset resolve script-parity-checklist-template
~~~

`info` soll `cross-platform-governance` in Version v0.2.9 zeigen. `resolve` zeigt, aus welcher Quelle die Vorlage stammt. Prüfe diese Quelle vor der Nutzung. Bei Abweichungen kläre zuerst das Projektprofil.

<a id="example"></a>

## Praxisbeispiel

Nutze eine Testdatei namens `Mai 01.csv`. Prüfe in PowerShell und Bash, ob beide Varianten genau diese Datei lesen. Vergleiche Ausgabe und Rückgabecode. Nenne nur die Systeme, auf denen du den Test ausgeführt hast.

Nenne das Skript, die Betriebssysteme und die verfügbaren Varianten für Bash und PowerShell.

Beispiel für den Chat mit deinem KI-Assistenten. Ersetze Beispielpfade und nutze nur freigegebene Daten.

~~~text
Nutze script-parity-checklist-template für check-example.sh und check-example.ps1. Plane docs/cross-platform/check-example.md, Manpage und bilinguale PowerShell-Hilfe samt nativen Tests.
~~~

**Ergebnis prüfen**

Vergleiche Verhalten, Vorschau, Fehlercodes und Hilfe. Nenne begründete Unterschiede und offene Tests.

Besprich offene Fragen. Hole vor Änderungen oder einer Lieferung die nötige Freigabe ein.

<a id="terms"></a>

## Begriffe und Nachweise

- **Parität:** Fachlich gleiches Verhalten; nicht identischer Quelltext.
- **Manpage:** Lokal lesbare Unix-Handbuchseite, meist mit man aufrufbar.
- **WhatIf / Dry-Run:** Vorschau geplanter Änderungen; die genauen Seiteneffekte des jeweiligen Tools prüfen.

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

Prüfe das Verhalten auf dem jeweiligen Betriebssystem. Eine korrekte Schreibweise allein genügt nicht. Begründe Ausnahmen und bewahre alle Pflichtprüfungen.

Fehlt ein Befehl, vergleiche die installierte Version mit der Paketbeschreibung. Frage bei Unklarheiten deine Betreuung. Lass die Prüfungen eingeschaltet.

Ziele sind verständliche Sprache auf CEFR B2 und die anwendbaren Kriterien der WCAG 2.2 AA. Prüfe die Tastaturbedienung und die Ausgabe mit einem Vorleseprogramm. Halte fest, was du noch nicht testen konntest.

<a id="references"></a>

## Quellen und Vorlagen

- [`script-parity-checklist-template`](../templates/script-parity-checklist-template.md)
- [`man-page-template`](../templates/man-page-template.md)
- [`powershell-help-template`](../templates/powershell-help-template.md)

Wähle die Vorlage, die du für deine Aufgabe brauchst. Nutze vorhandene Belege, wenn sie passen. JSON-Feldnamen bleiben technische Bezeichner, keine zu übersetzenden Schlüssel.

- [Manifest und Voraussetzungen](../preset.yml)
- [Zuordnung der Befehle zu Rollen](../model-routing.json)
- [Dokumentationsumfang, Sichtung und Prüfgrenzen](documentation-closeout.md)

## Start aus dem ausgelieferten Paket

Übernimm die Beispiele aus dem fertigen Handbuch. Starte das ausgelieferte Paket je unterstützter Umgebung mit frischem Benutzerprofil aus einem anderen Ordner, auch mit Leerzeichen im Pfad. Belege Startordner, aufgelöste Laufzeit, geladene Komponenten, Soll- und Istausgabe, Fehlerkorrektur und Beenden. Ein fehlgeschlagener Start bleibt ein Fehler.

Paketprüfsumme · Plattform · Shell · Verzeichniswechsel · Befehl · Start · Ergebnis · Exitcode. Fehlt bei unverändertem Starter eine Bibliothek, muss die Startprüfung fehlschlagen. Danach mit vollständigem Paket wiederholen.
