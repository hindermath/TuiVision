"""Read-only comparison of project-declared documentation review instructions."""
import argparse
import hashlib
import json
from pathlib import Path
import sys


SOURCE = Path(__file__).resolve().parents[1] / "templates/agent-file-addendum.md"
START = "<!-- documentation-review:start -->"
END = "<!-- documentation-review:end -->"


def block(text, path):
    if text.count(START) != 1 or text.count(END) != 1:
        raise ValueError(f"{path}: Prüfblock fehlt oder mehrfach / missing or duplicate review block")
    body = text.partition(START)[2].partition(END)
    if not body[1] or not body[0].strip():
        raise ValueError(f"{path}: Prüfblock ungültig / invalid review block")
    return body[0]


def local_file(root, name):
    if not isinstance(name, str) or not name.strip() or any(
        p in ("", ".", "..") or ":" in p or "\\" in p for p in name.split("/")
    ):
        raise ValueError(f"{name!r}: relativen Pfad verwenden / use relative path")
    path = (root / name).resolve()
    if root not in path.parents or not path.is_file():
        raise ValueError(f"{name!r}: fehlt oder außerhalb / missing or outside project")
    return path


def unique_object(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError("Doppelter JSON-Schlüssel / duplicate JSON key")
    return obj


def check(inventory, required=()):
    rule = block(SOURCE.read_text(encoding="utf-8-sig"), SOURCE)
    root = inventory.resolve().parent
    data = json.loads(inventory.read_text(encoding="utf-8-sig"), object_pairs_hook=unique_object)
    rows = data.get("surfaces") if isinstance(data, dict) else None
    if not isinstance(rows, list) or not rows:
        raise ValueError("surfaces: nicht leere Liste erwartet / nonempty list required")

    files = set()
    templates = {}
    commands = []
    for row in rows:
        if not isinstance(row, dict) or row.get("kind") not in ("guidance", "template", "command"):
            raise ValueError("surfaces: unbekannte Art / unknown kind")
        name = row.get("path")
        path = local_file(root, name)
        if path in files:
            raise ValueError(f"{name}: doppelt / duplicate")
        files.add(path)
        if "deviation" in row:
            note = row["deviation"]
            if not isinstance(note, dict) or any(
                not isinstance(note.get(key), str) or not note[key].strip()
                for key in ("reason", "owner", "trigger")
            ):
                raise ValueError(f"{name}: Abweichung unvollständig / incomplete deviation")
        text = path.read_text(encoding="utf-8-sig")
        if block(text, name) != rule:
            raise ValueError(f"{name}: Prüfblock veraltet / stale review block")
        if row["kind"] == "template":
            templates[name] = hashlib.sha256(text.encode("utf-8")).hexdigest()
        elif row["kind"] == "command":
            commands.append((row, path, text))

    for name in required:
        if local_file(root, name) not in files:
            raise ValueError(f"{name}: fehlt im Inventar / missing from inventory")

    for row, path, actual in commands:
        if not isinstance(row.get("template"), str) or row["template"] not in templates:
            raise ValueError(f"{row['path']}: Vorlage nicht deklariert / undeclared template")
        if row.get("templateSha256") != templates[row["template"]]:
            raise ValueError(f"{row['template']}: Vorlage erneut prüfen / template review required")
        expected = local_file(root, row.get("expected"))
        if expected in files or expected.samefile(path):
            raise ValueError(f"{row['path']}: getrennte Referenz nötig / separate expected file required")
        if "{CORE_TEMPLATE}" in actual or actual != expected.read_text(encoding="utf-8-sig"):
            raise ValueError(f"{row['path']}: Ausgabe veraltet oder unvollständig / stale or incomplete command")
    return len(files)


def main():
    parser = argparse.ArgumentParser(description="Parität nur lesen / check parity without writing")
    parser.add_argument("inventory", type=Path, help="Projektinventar (JSON) / project inventory (JSON)")
    try:
        parser.add_argument("--required", action="append", default=[],
                            help="Pflichtpfad, wiederholbar / required surface, repeatable")
        args = parser.parse_args()
        count = check(args.inventory, args.required)
    except (OSError, ValueError, RuntimeError) as error:
        print(f"Fehler / FAIL: {error}", file=sys.stderr)
        return 1
    print(f"PASS: {count} geprüfte Dateien / files checked")
    return 0


if __name__ == "__main__":
    sys.exit(main())
