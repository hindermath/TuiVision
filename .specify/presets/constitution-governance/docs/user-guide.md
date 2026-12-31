# Constitution Governance – Anleitung

<!-- current-package: 0.2.2 -->

[English](user-guide.EN.md) · [Technische Referenz](../README.md)

**v0.2.2** · [Veröffentlichung](https://github.com/hindermath/spec-kit-preset-constitution-governance/releases)

[Start](#start) · [Beispiel](#example) · [Begriffe](#terms) · [Rollen](#routing) · [Fehlerhilfe](#help) · [Quellen](#references)

<a id="start"></a>

## Erste Schritte

Erstelle oder prüfe die verbindlichen Regeln eines Projekts.

Ab dem ersten Ausbildungsjahr in allen vier IHK-IT-Berufen. Du brauchst keine Erfahrung mit Spec Kit. Ein Preset ergänzt dein Projekt um Vorlagen oder Regeln.

Für Fachinformatiker*innen (Anwendungsentwicklung, Systemintegration, Daten- und Prozessanalyse, Digitale Vernetzung), IT-System-Elektroniker*innen sowie Kaufleute für IT-System-Management und für Digitalisierungsmanagement.

Öffne den Hauptordner des mit Spec Kit eingerichteten Zielprojekts. Dort liegt `.specify`. Prüfe den Ordner mit `Get-Location` in PowerShell 7 oder `pwd` in Bash.

Prüfe zuerst die Installation mit den folgenden beiden Terminalbefehlen. Falls das Preset fehlt, lies die [Installationshinweise](../README.md#preset-start).

~~~text
specify preset info constitution-governance
specify preset resolve constitution-governance-draft
~~~

`info` soll `constitution-governance` in Version v0.2.2 zeigen. `resolve` zeigt, aus welcher Quelle die Vorlage stammt. Prüfe diese Quelle vor der Nutzung. Bei Abweichungen kläre zuerst das Projektprofil.

<a id="example"></a>

## Praxisbeispiel

Für ein neues Lagerprogramm gilt die Vorgabe „Alle Änderungen brauchen eine Prüfung“. Vergleiche diese Vorgabe mit dem Entwurf. Fehlt die Prüfung, kläre die Abweichung vor der Freigabe.

Wähle die Projektebene und die bestätigte Quelle der übergeordneten Regeln.

Beispiel für den Chat mit deinem KI-Assistenten. Ersetze Beispielpfade und nutze nur freigegebene Daten.

~~~text
Erkläre mit speckit.constitution-status, ob beide Verfassungsdateien übereinstimmen. Zeige fehlende Angaben. Ändere nichts.
~~~

**Ergebnis prüfen**

Vergleiche `constitution.md` und `.specify/memory/constitution.md`. Fehlen beide, beginne mit einem Entwurf über `speckit.constitution-create`. Lass ihn vor dem Schreiben freigeben.

Besprich offene Fragen. Hole vor Änderungen oder einer Lieferung die nötige Freigabe ein.

<a id="terms"></a>

## Begriffe und Nachweise

- **Verfassung** legt verbindliche Projektregeln fest.
- **Übergeordnete Quelle** liefert Regeln für die nächste Projektebene.

Eine Prüfsumme (Hash) hilft dir, Änderungen an einer Datei zu erkennen. Bewahre die ursprünglichen Belege auf. Wo diese Kürzel vorkommen, bedeutet `Applicable` „betrifft uns“, `N/A` „trifft aus diesem Grund nicht zu“ und `Open` „noch zu klären“. Halte bei offenen Fragen Zuständigkeit und nächsten Schritt fest.

<a id="routing"></a>

## Befehle und Rollen

Die Rolle beschreibt die Art der Aufgabe. Die Tabelle zeigt die Zuordnung in [model-routing.json](../model-routing.json).

| Befehl | Rolle |
|---|---|
| `speckit.constitution-create` | `frontier-reasoning` |
| `speckit.constitution-review` | `frontier-reasoning` |
| `speckit.constitution-update` | `frontier-reasoning` |
| `speckit.constitution-status` | `script-only` |

`script-only` bedeutet, dass ein Skript die Aufgabe ohne Modell erledigt. Die Installation wechselt kein Modell. Treffen mehrere Vorgaben zusammen, beachtet der autonome Ablauf die stärkste erforderliche Rolle. Die Priorität regelt die Reihenfolge der Vorlagen. Auch ein reiner Zugriffstest kann Kontingent verbrauchen und braucht eine eigene Freigabe.

<a id="help"></a>

## Fehlerhilfe

Bei nur einer Datei oder abweichenden Inhalten zuerst die Ursache klären. Ein fehlendes `origin` aktiviert niemals automatisch `LocalRegistered`.

Fehlt ein Befehl, vergleiche die installierte Version mit der Paketbeschreibung. Frage bei Unklarheiten deine Betreuung. Lass die Prüfungen eingeschaltet.

Ziele sind verständliche Sprache auf CEFR B2 und die anwendbaren Kriterien der WCAG 2.2 AA. Prüfe die Tastaturbedienung und die Ausgabe mit einem Vorleseprogramm. Halte fest, was du noch nicht testen konntest.

<a id="references"></a>

## Quellen und Vorlagen

[Paketbeschreibung](../preset.yml) · [Befehle und Rollen](../model-routing.json)

[Registrierung und Freigabe](../README.md)
