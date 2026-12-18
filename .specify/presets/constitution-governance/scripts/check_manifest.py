#!/usr/bin/env python3
"""Check that each declared preset payload exists; PyYAML is optional."""
from pathlib import Path
import re

root = Path(__file__).resolve().parents[1]
manifest = (root / "preset.yml").read_text(encoding="utf-8")
assert 'id: "constitution-governance"' in manifest
assert 'version: "0.1.5"' in manifest
paths = re.findall(r'^\s+file: "([^"]+)"$', manifest, re.M)
assert len(paths) == 8, paths
for path in paths:
    assert (root / path).is_file(), path
print(f"Manifest payloads: {len(paths)} present")
