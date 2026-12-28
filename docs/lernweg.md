# TuiVision – Textfenster und Tastatur

[English](lernweg.en.md) · [Projektübersicht](../README.md)

TuiVision ist eine C#-Bibliothek für Oberflächen aus Text. Sie greift Ideen von Turbo Vision auf. In der Beispielanwendung Desklogo prüfst du, wie du die Hilfe ohne Maus erreichst.

## Wo fange ich an?

Öffne deine lokale Kopie von `TuiVision`. Gib `git rev-parse --show-toplevel` ein.
Öffne den angezeigten Ordner im Terminal. Er enthält `examples/Desklogo/DesklogoApp.cs`.

Prüfe mit `dotnet --version`, ob das .NET-Entwicklungspaket (SDK) 11 verfügbar ist. Der erste Lauf kann Pakete aus dem Internet laden und lokale Build-Dateien erzeugen. Nutze ein Terminal mit mindestens 80 Spalten und 25 Zeilen.

## Ausprobieren

PowerShell 7 und Bash verwenden hier denselben Befehlssatz.

```powershell
dotnet run --project examples/Desklogo
```

## Ergebnis prüfen

Öffne im Menü `Help` den Eintrag `Description` mit der Tastatur. Lies die Beschreibung und beende die Anwendung mit `Strg+Q`. Notiere, ob du den aktuellen Menüpunkt jederzeit erkennen konntest.

Wenn die Anzeige abgeschnitten ist, vergrößere dein Terminal auf mindestens 80 Spalten und 25 Zeilen. Halte den Wortlaut einer Meldung über fehlende Funktionen fest.

## Beobachtung erklären

Vergleiche ein großes und ein kleineres Fenster. Kannst du die Hilfe jeweils öffnen und zurückkehren? Beschreibe die Tasten und den Text der Statuszeile. Damit kann eine andere Person deinen Versuch ohne Bildschirmfoto nachvollziehen.

[Quelle der Übung lesen](https://github.com/hindermath/TuiVision/blob/main/examples/Desklogo/DesklogoApp.cs) · [Desklogo und weitere Beispiele](../docs/guides/getting-started.md)
