# Parallel Autonomous Run Governance – Anleitung

<!-- current-package: 0.5.1 -->

[English](user-guide.EN.md) · [Technische Referenz](../README.md)

**v0.5.1** · [Veröffentlichung](https://github.com/hindermath/spec-kit-preset-parallel-autonomous-run-governance/releases) · [Versionshinweise v0.5.1](release-0.5.1-validation.md) · [Früherer Nachweis v0.2.8](release-0.2.8-validation.md)

[Start](#start) · [Beispiel](#example) · [Begriffe](#terms) · [Rollen](#routing) · [Fehlerhilfe](#help) · [Quellen](#references)

<a id="start"></a>

## Erste Schritte

Koordiniere unabhängige Arbeiten und prüfe vor dem Zusammenführen, ob sie zusammenpassen.

Ab dem ersten Ausbildungsjahr in allen vier IHK-IT-Berufen. Du brauchst keine Erfahrung mit Spec Kit. Ein Preset ergänzt dein Projekt um Vorlagen oder Regeln.

Für Fachinformatiker*innen (Anwendungsentwicklung, Systemintegration, Daten- und Prozessanalyse, Digitale Vernetzung), IT-System-Elektroniker*innen sowie Kaufleute für IT-System-Management und für Digitalisierungsmanagement.

Öffne den Hauptordner des mit Spec Kit eingerichteten Zielprojekts. Dort liegt `.specify`. Prüfe den Ordner mit `Get-Location` in PowerShell 7 oder `pwd` in Bash.

Prüfe zuerst die Installation mit den folgenden beiden Terminalbefehlen. Falls das Preset fehlt, lies die [Installationshinweise](../README.md#preset-start).

~~~text
specify preset info parallel-autonomous-run-governance
specify preset resolve parallel-campaign-template
~~~

`info` soll `parallel-autonomous-run-governance` in Version v0.5.1 zeigen. `resolve` zeigt, aus welcher Quelle die Vorlage stammt. Prüfe diese Quelle vor der Nutzung. Bei Abweichungen kläre zuerst das Projektprofil.

<a id="example"></a>

## Praxisbeispiel

Zwei Teams arbeiten getrennt an Import und Export. Beide wollen dieselbe Anleitung ändern. Lege fest, wer die Beiträge nacheinander übernimmt. Prüfe danach beide Beispiele zusammen.

Eine Kampagne fasst mehrere Arbeitsabläufe zusammen. Nenne die einzelnen Abläufe (Worker), gemeinsam genutzte Dateien, lokale Werkzeuge und Lieferrechte.

Beispiel für den Chat mit deinem KI-Assistenten. Ersetze Beispielpfade und nutze nur freigegebene Daten.

~~~text
$speckit-parallel-autonomous-status — Kampagne nur lesen, Worker-Blocker und nächste Aktion berichten. Keine Worker starten und nicht konsolidieren.
~~~

**Ergebnis prüfen**

Prüfe für jeden Ablauf, welche Ergebnisse noch fehlen und wann das Team sie zusammenführen darf. Ändert eine gemeinsame Datei nur nacheinander.

Besprich offene Fragen. Hole vor Änderungen oder einer Lieferung die nötige Freigabe ein.

DE: Ab 0.4.0 je Worker oder Serienschritt `documentationWrites` angeben und [Dokumentationsnachweise prüfen](documentation-impact.md).

Ab 0.3.0 kann ein Worker mehrere Aufträge nacheinander im selben Arbeitsordner bearbeiten. [Serien einrichten und fortsetzen](worker-series.md).

Parallel **0.5.1** erfordert Autonomous **>=0.7.0**. Aktuelle Beispiele sind keine Behauptung eines neuen Live-Kampagnentests.

<a id="terms"></a>

## Begriffe und Nachweise

- **Worker:** Ein kontrollierter einzelner Feature-Lauf, nicht eine unbegrenzt berechtigte Agenteninstanz.
- **Worktree:** Getrennte Git-Arbeitskopie für eine definierte Aufgabe.
- **Konsolidierung:** Geordnete Zusammenführung geprüfter Worker-Ergebnisse nach eigener Autorität.

Eine Prüfsumme (Hash) hilft dir, Änderungen an einer Datei zu erkennen. Bewahre die ursprünglichen Belege auf. Wo diese Kürzel vorkommen, bedeutet `Applicable` „betrifft uns“, `N/A` „trifft aus diesem Grund nicht zu“ und `Open` „noch zu klären“. Halte bei offenen Fragen Zuständigkeit und nächsten Schritt fest.

<a id="routing"></a>

## Befehle und Rollen

Die Rolle beschreibt die Art der Aufgabe. Die Tabelle zeigt die Zuordnung in [model-routing.json](../model-routing.json).

| Befehl | Rolle |
|---|---|
| `speckit.parallel-autonomous` | `frontier-reasoning` |
| `speckit.parallel-autonomous-status` | `fast-mechanical` |
| `speckit.parallel-autonomous-stop` | `script-only` |
| `speckit.parallel-autonomous-resume` | `frontier-reasoning` |
| `speckit.parallel-autonomous-consolidate` | `coding-review` |

`script-only` bedeutet, dass ein Skript die Aufgabe ohne Modell erledigt. Die Installation wechselt kein Modell. Treffen mehrere Vorgaben zusammen, beachtet der autonome Ablauf die stärkste erforderliche Rolle. Die Priorität regelt die Reihenfolge der Vorlagen. Auch ein reiner Zugriffstest kann Kontingent verbrauchen und braucht eine eigene Freigabe.

Parallel **0.5.1** erfordert Autonomous **>=0.7.0**. Aktuelle Beispiele sind keine Behauptung eines neuen Live-Kampagnentests.

<a id="help"></a>

## Fehlerhilfe

Fehlt Autonomous Run in einem Arbeitsprojekt oder ist ein Ergebnis veraltet, halte die Übergabe an. Prüfe zuerst den betroffenen Ablauf.

Fehlt ein Befehl, vergleiche die installierte Version mit der Paketbeschreibung. Frage bei Unklarheiten deine Betreuung. Lass die Prüfungen eingeschaltet.

Ziele sind verständliche Sprache auf CEFR B2 und die anwendbaren Kriterien der WCAG 2.2 AA. Prüfe die Tastaturbedienung und die Ausgabe mit einem Vorleseprogramm. Halte fest, was du noch nicht testen konntest.

<a id="references"></a>

## Quellen und Vorlagen

- [`parallel-campaign-template`](../templates/parallel-campaign-template.json)
- [`parallel-runner-profiles-template`](../templates/parallel-runner-profiles-template.json)
- [`parallel-runner-profiles-examples`](../templates/parallel-runner-profiles-examples.json)
- [`parallel-campaign-state-template`](../templates/parallel-campaign-state-template.json)
- [`parallel-worker-result-template`](../templates/parallel-worker-result-template.json)
- [`parallel-autonomous-runbook-template`](../templates/parallel-autonomous-runbook-template.md)
- [`parallel-autonomous-evidence-template`](../templates/parallel-autonomous-evidence-template.md)
- [`parallel-autonomous-retrospective-template`](../templates/parallel-autonomous-retrospective-template.md)

Wähle die Vorlage, die du für deine Aufgabe brauchst. Nutze vorhandene Belege, wenn sie passen. JSON-Feldnamen bleiben technische Bezeichner, keine zu übersetzenden Schlüssel.

- [Manifest und Voraussetzungen](../preset.yml)
- [Zuordnung der Befehle zu Rollen](../model-routing.json)
- [Dokumentationsumfang, Sichtung und Prüfgrenzen](documentation-closeout.md)

## Optionale Feature-Prüfung

Falls das vertrauenswürdige Projektprofil `security-scan-governance` aktiviert,
vor der Implementierung `speckit.security-scan-status` aufrufen. Bei fehlendem
Preset anhalten. Nach den Funktionstests jedes Features, auch bei
`LocalImplementation`, den aktuellen Stand über `speckit.security-scan` erfassen.
Den Befehl `speckit.security-scan-review` als Pflichtprüfung mit den Tokens
`Test-FeatureEvidence` und `review` deklarieren. Nur ein aktuelles `Pass`
erlaubt Abschluss und abhängige Übergabe. Ergebnis außerhalb des Prüfumfangs
unveränderlich ablegen und über `handoffPath` und `handoffSha256` referenzieren.
Vor Fortsetzung Vorgänger, Prüfsumme, Gültigkeit und Ausgangsstand prüfen.
Bei Änderungen und vor dem Merge den gemeinsamen PR-Stand neu bewerten.
Kein Admin-Bypass für technische Befunde. Ohne aktiviertes Profil bleiben
bestehende Regeln unverändert.
Bei ausstehenden Nachweisen nur abhängige Worker pausieren. Unabhängige
Serien dürfen fortfahren. Übergreifende Integritäts- und Sicherheitsstopps
bleiben verbindlich. Im Worker-Beleg die Prüfsumme mitführen und bei
Konsolidierung das Gesamtergebnis erneut prüfen.
