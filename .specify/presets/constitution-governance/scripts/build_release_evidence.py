#!/usr/bin/env python3
"""Build a source SBOM from the exact committed preset tree."""
import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
VERSION = "0.1.5"


def git(*args):
    return subprocess.run(["git", "-C", str(ROOT), *args], check=True,
                          capture_output=True).stdout


def write_sbom(payload):
    if os.name == "nt":
        raise SystemExit("release evidence requires the POSIX release runner")
    flags = os.O_RDONLY | os.O_DIRECTORY | getattr(os, "O_NOFOLLOW", 0)
    root_fd = os.open(ROOT, flags)
    try:
        root = os.fstat(root_fd)
        if root.st_uid != os.geteuid() or root.st_mode & 0o022:
            raise SystemExit("unsafe release repository directory")
        try:
            os.mkdir("dist", mode=0o700, dir_fd=root_fd)
        except FileExistsError:
            pass
        dist_fd = os.open("dist", flags, dir_fd=root_fd)
        try:
            directory = os.fstat(dist_fd)
            if directory.st_uid != os.geteuid() or directory.st_mode & 0o022:
                raise SystemExit("unsafe release output directory")
            name = "constitution-governance-v0.1.5.spdx.json"
            fd = os.open(name, os.O_WRONLY | os.O_CREAT | os.O_EXCL | getattr(os, "O_NOFOLLOW", 0),
                         0o600, dir_fd=dist_fd)
            with os.fdopen(fd, "wb") as stream:
                stream.write(payload)
                stream.flush()
                os.fsync(stream.fileno())
        finally:
            os.close(dist_fd)
    finally:
        os.close(root_fd)


def main():
    if os.name == "nt":
        raise SystemExit("release evidence requires the POSIX release runner")
    if len(sys.argv) != 1:
        raise SystemExit("usage: build_release_evidence.py")
    commit = git("rev-parse", "HEAD").decode().strip()
    tag = git("describe", "--tags", "--exact-match").decode().strip()
    if os.environ.get("GITHUB_ACTIONS") == "true" and os.environ.get("GITHUB_REF") != f"refs/tags/v{VERSION}":
        raise SystemExit("release trigger must be the exact v0.1.5 tag")
    if tag != f"v{VERSION}" or git("rev-parse", f"{tag}^{{commit}}").decode().strip() != commit:
        raise SystemExit("HEAD must be the immutable v0.1.5 tag")
    created = dt.datetime.fromtimestamp(int(git("show", "-s", "--format=%ct", "HEAD")),
                                        dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    paths = [p.decode() for p in git("ls-files", "-z").split(b"\0") if p]
    files = []
    relationships = [{"spdxElementId": "SPDXRef-DOCUMENT", "relatedSpdxElement": "SPDXRef-Package",
                      "relationshipType": "DESCRIBES"}]
    for index, name in enumerate(paths):
        content = git("show", f"HEAD:{name}")
        file_id = f"SPDXRef-File-{index + 1}"
        files.append({"fileName": f"./{name}", "SPDXID": file_id,
                      "checksums": [{"algorithm": "SHA256", "checksumValue": hashlib.sha256(content).hexdigest()}],
                      "licenseConcluded": "NOASSERTION", "copyrightText": "NOASSERTION"})
        relationships.append({"spdxElementId": "SPDXRef-Package", "relatedSpdxElement": file_id,
                              "relationshipType": "CONTAINS"})
    document = {"spdxVersion": "SPDX-2.3", "dataLicense": "CC0-1.0", "SPDXID": "SPDXRef-DOCUMENT",
                "name": f"constitution-governance-v{VERSION}",
                "documentNamespace": f"https://github.com/hindermath/spec-kit-preset-constitution-governance/releases/tag/{tag}#commit-{commit}",
                "creationInfo": {"created": created, "creators": ["Tool: build_release_evidence.py-v1"]},
                "packages": [{"name": "constitution-governance", "SPDXID": "SPDXRef-Package",
                              "versionInfo": VERSION, "downloadLocation": "NOASSERTION",
                              "filesAnalyzed": True, "licenseConcluded": "MIT", "licenseDeclared": "MIT",
                              "copyrightText": "NOASSERTION"}],
                "files": files, "relationships": relationships}
    write_sbom((json.dumps(document, indent=2, sort_keys=True) + "\n").encode("utf-8"))
    print(f"SPDX files: {len(files)} at {commit}")


if __name__ == "__main__":
    main()
