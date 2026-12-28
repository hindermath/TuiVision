# TuiVision – Text windows and keyboard input

[Deutsch](lernweg.md) · [Project overview](../README.en.md)

TuiVision is a C# library for text interfaces based on ideas from Turbo Vision. Use the Desklogo sample to check how to reach help without a mouse.

## Where to start

Open your local copy of `TuiVision`. Run `git rev-parse --show-toplevel` and open the
printed directory in your terminal. It contains `examples/Desklogo/DesklogoApp.cs`.

Use `dotnet --version` to check for the .NET development kit (SDK) 11. The first run may download packages and create local build files. Use a terminal with at least 80 columns and 25 rows.

## Try it

PowerShell 7 and Bash use the same commands here.

```powershell
dotnet run --project examples/Desklogo
```

## Check the result

Use the keyboard to select `Description` from the `Help` menu. Read the description and quit with `Ctrl+Q`. Note whether you could always tell which item had focus.

If the display is cut off, enlarge the terminal to at least 80 columns and 25 rows. Record the text of any message about missing capabilities.

## Explain your observation

Compare a large and a smaller window. Can you open help and return in each? Record the keys and the status line text so that someone else can repeat the test without a screenshot.

[Read the source for this exercise](https://github.com/hindermath/TuiVision/blob/main/examples/Desklogo/DesklogoApp.cs) · [Desklogo and further examples](../docs/guides/getting-started.md)
