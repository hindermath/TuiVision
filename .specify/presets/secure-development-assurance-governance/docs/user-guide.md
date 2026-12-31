# Secure Development Assurance Governance – Anleitung

<!-- current-package: 0.1.13 -->

[English](user-guide.EN.md) · [Technische Referenz](../README.md)

**v0.1.13** · [Veröffentlichung](https://github.com/hindermath/spec-kit-preset-secure-development-assurance-governance/releases) · [Versionshinweise v0.1.13](release-0.1.13-validation.md) · [Früherer Nachweis v0.1.7](release-0.1.7-validation.md)

[Start](#start) · [Beispiel](#example) · [Begriffe](#terms) · [Rollen](#routing) · [Fehlerhilfe](#help) · [Quellen](#references)

<a id="start"></a>

## Erste Schritte

Prüfe, ob die Belege zur sicheren Entwicklung noch zum Projektstand passen.

Ab dem ersten Ausbildungsjahr in allen vier IHK-IT-Berufen. Du brauchst keine Erfahrung mit Spec Kit. Ein Preset ergänzt dein Projekt um Vorlagen oder Regeln.

Für Fachinformatiker*innen (Anwendungsentwicklung, Systemintegration, Daten- und Prozessanalyse, Digitale Vernetzung), IT-System-Elektroniker*innen sowie Kaufleute für IT-System-Management und für Digitalisierungsmanagement.

Öffne den Hauptordner des mit Spec Kit eingerichteten Zielprojekts. Dort liegt `.specify`. Prüfe den Ordner mit `Get-Location` in PowerShell 7 oder `pwd` in Bash.

Prüfe zuerst die Installation mit den folgenden beiden Terminalbefehlen. Falls das Preset fehlt, lies die [Installationshinweise](../README.md#preset-start).

~~~text
specify preset info secure-development-assurance-governance
specify preset resolve secure-development-evidence-contract
~~~

`info` soll `secure-development-assurance-governance` in Version v0.1.13 zeigen. `resolve` zeigt, aus welcher Quelle die Vorlage stammt. Prüfe diese Quelle vor der Nutzung. Bei Abweichungen kläre zuerst das Projektprofil.

<a id="example"></a>

## Praxisbeispiel

Seit der Prüfung hat sich die Anmeldung geändert. Vergleiche den geprüften Stand mit der Änderung. Lass die betroffene Prüfung erneuern. Für die fachlichen Regeln brauchst du `security-governance` ab 0.6.1.

Nenne den Ordner mit den Nachweisen. Für eine Prüfung brauchst du auch den Prüfpunkt, die Kennung des Vorgangs und die Betriebsart.

Beispiel für den Chat mit deinem KI-Assistenten. Ersetze Beispielpfade und nutze nur freigegebene Daten.

~~~text
$speckit-secure-development-status docs/security/secure-development/2026-10-23-example — nur den vorhandenen Kontext prüfen und die nächste Aktion erklären.
~~~

**Ergebnis prüfen**

Prüfe Ausgangsstand, Änderung, Abschluss und Folgen für das Container-Abbild einzeln. Trenne technische Prüfung, Pilotfreigabe, Projektabnahme und allgemeine Freigabe. Die Statusabfrage legt keine Belege an.

Besprich offene Fragen. Hole vor Änderungen oder einer Lieferung die nötige Freigabe ein.

Prüfe vor der ersten Änderung im gewählten Kontext das Gate `baseline`.
Nach erfolgreicher Prüfung des gebundenen Manifests meldet das Inventar
fehlende Dateien, abweichende Versionen und fehlerhafte Bindungen je Pfad.
Ein Beispiel sind eine fehlende Checkliste und ein geändertes Projektdokument
im selben Lauf. Die Prüfung endet dann mit Code 2. Bei ungültigem Manifest
stoppt sie vor dem Lesen der referenzierten Dateien.

Die Projektintegration pflegt die Quellen und Bindungen. Der Validator
ändert sie nicht. Zusätzliche mitgeltende Dokumente im Manifest benötigen
eine eigene Bindung. Dateien außerhalb des Inventars bleiben unberührt.
Prüfe nach einer autorisierten Korrektur erneut. Ein gültiges Inventar
ersetzt weder die Prüfung des Gate-Ergebnisses noch `delta`,
`image-impact`, `closure` oder eine menschliche Entscheidung.

<a id="terms"></a>

## Begriffe und Nachweise

- **Gate:** Benannter Prüfpunkt, hier Baseline, Änderung, Abschluss oder Image-Auswirkung.
- **Evidence-Matrix:** Übersicht, welcher Nachweis welchen Prüfpunkt belegt; kein automatisches Gütesiegel.
- **Hashbindung:** Prüfsumme bindet Evidence an genau einen Quellenstand.

Eine Prüfsumme (Hash) hilft dir, Änderungen an einer Datei zu erkennen. Bewahre die ursprünglichen Belege auf. Wo diese Kürzel vorkommen, bedeutet `Applicable` „betrifft uns“, `N/A` „trifft aus diesem Grund nicht zu“ und `Open` „noch zu klären“. Halte bei offenen Fragen Zuständigkeit und nächsten Schritt fest.

<a id="routing"></a>

## Befehle und Rollen

Die Rolle beschreibt die Art der Aufgabe. Die Tabelle zeigt die Zuordnung in [model-routing.json](../model-routing.json).

| Befehl | Rolle |
|---|---|
| `speckit.secure-development-status` | `fast-mechanical` |
| `speckit.secure-development-review` | `frontier-reasoning` |

Die Installation wechselt kein Modell. Treffen mehrere Vorgaben zusammen, beachtet der autonome Ablauf die stärkste erforderliche Rolle. Die Priorität regelt die Reihenfolge der Vorlagen. Auch ein reiner Zugriffstest kann Kontingent verbrauchen und braucht eine eigene Freigabe.

<a id="help"></a>

## Fehlerhilfe

Fehlt der Vorgang, ist die Prüfung abgelaufen oder hat sich die Prüfsumme geändert, kläre die Ursache. Bewahre die Originalbelege auf.

Fehlt ein Befehl, vergleiche die installierte Version mit der Paketbeschreibung. Frage bei Unklarheiten deine Betreuung. Lass die Prüfungen eingeschaltet.

Ziele sind verständliche Sprache auf CEFR B2 und die anwendbaren Kriterien der WCAG 2.2 AA. Prüfe die Tastaturbedienung und die Ausgabe mit einem Vorleseprogramm. Halte fest, was du noch nicht testen konntest.

<a id="references"></a>

## Quellen und Vorlagen

- [`secure-development-evidence-contract`](../templates/secure-development-evidence-contract.md)

Wähle die Vorlage, die du für deine Aufgabe brauchst. Nutze vorhandene Belege, wenn sie passen. JSON-Feldnamen bleiben technische Bezeichner, keine zu übersetzenden Schlüssel.

- [Manifest und Voraussetzungen](../preset.yml)
- [Zuordnung der Befehle zu Rollen](../model-routing.json)
- [Dokumentationsumfang, Sichtung und Prüfgrenzen](documentation-closeout.md)
