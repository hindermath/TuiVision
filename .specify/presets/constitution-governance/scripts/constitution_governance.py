#!/usr/bin/env python3
"""Bounded constitution pair lifecycle. Python stdlib is the shared platform engine."""
import argparse
import base64
import datetime as dt
import hashlib
import html
import json
import os
from pathlib import Path
import re
import secrets
import stat
import subprocess
import sys
import tempfile

ROOT = Path("constitution.md")
MIRROR = Path(".specify/memory/constitution.md")
MARKER = "<!-- constitution-governance: "
SHA = re.compile(r"[0-9a-f]{64}\Z")
COMMIT = re.compile(r"[0-9a-f]{40}\Z")
VERSION = re.compile(r"\*\*Version\*\*: ([0-9]+)\.([0-9]+)\.([0-9]+) \| \*\*Ratified\*\*: (\d{4}-\d{2}-\d{2}) \| \*\*Last Amended\*\*: (\d{4}-\d{2}-\d{2})")
MIB = 1024 * 1024
MAX_FILE = 2 * MIB
MAX_CONTEXT = 128 * 1024
MAX_MANIFEST = 128 * 1024
MAX_ADDENDUM = MIB
MAX_ADDENDA_TOTAL = 8 * MIB
MAX_PRESET_COUNT = 128


class Rejected(Exception):
    def __init__(self, result, reason):
        super().__init__(reason)
        self.result = result


def fail(reason, result="Blocked"):
    raise Rejected(result, reason)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def _posix_open_path(path, directory=False):
    """Walk every component through descriptors; never follow an ancestor link."""
    if not hasattr(os, "O_NOFOLLOW") or not hasattr(os, "O_DIRECTORY"):
        fail("descriptor-relative no-follow access is unavailable", "NeedsClarification")
    selected = Path(path)
    if ".." in selected.parts:
        fail("parent segment in selected path")
    absolute = selected if selected.is_absolute() else Path.cwd() / selected
    components = absolute.parts[1:]
    if not components:
        fail("selected path has no file or directory component")
    flags = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW
    current = os.open("/", flags)
    try:
        for component in components[:-1]:
            following = os.open(component, flags, dir_fd=current)
            os.close(current)
            current = following
        final_flags = flags if directory else os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK
        return os.open(components[-1], final_flags, dir_fd=current)
    finally:
        os.close(current)


def safe_file(path, limit=MAX_FILE):
    path = Path(path)
    if ".." in path.parts:
        fail(f"file path has a parent segment: {path}")
    if not path.is_absolute():
        path = Path.cwd() / path
    if os.name != "nt":
        try:
            fd = _posix_open_path(path)
        except FileNotFoundError:
            return None
        except OSError:
            fail(f"unsafe file or symlink: {path}")
        with os.fdopen(fd, "rb") as stream:
            opened = os.fstat(stream.fileno())
            if not stat.S_ISREG(opened.st_mode):
                fail(f"not a regular file: {path}")
            if opened.st_size > limit:
                fail(f"file size exceeds limit: {path}")
            data = stream.read(limit + 1)
            if len(data) > limit:
                fail(f"file size exceeds limit: {path}")
            return data
    # A pinned parent prevents a lower-trust rename while Windows opens the
    # final file. The ACL check rejects directories another principal may edit.
    if has_link_component(path):
        fail(f"file path traverses a symlink or parent segment: {path}")
    parent_handle = _pin_windows_directory(path.parent)
    try:
        safe_directory(path.parent)
        return _safe_windows_file(path, limit)
    finally:
        _close_windows_handle(parent_handle)


def _safe_windows_file(path, limit):
    import ctypes
    import msvcrt
    from ctypes import wintypes
    if has_link_component(path) or ":" in path.name or not path.name:
        fail(f"unsafe Windows file: {path}")
    kernel = ctypes.WinDLL("kernel32", use_last_error=True)
    create = kernel.CreateFileW
    create.argtypes = [wintypes.LPCWSTR, wintypes.DWORD, wintypes.DWORD, wintypes.LPVOID,
                       wintypes.DWORD, wintypes.DWORD, wintypes.HANDLE]
    create.restype = wintypes.HANDLE
    # OPEN_EXISTING, FILE_FLAG_OPEN_REPARSE_POINT, allow readers only.
    handle = create(str(path), 0x80000000, 1, None, 3, 0x00200000, None)
    if not handle or handle == ctypes.c_void_p(-1).value:
        if ctypes.get_last_error() in (2, 3):
            return None
        fail(f"cannot open Windows file: {path}")
    try:
        info = _windows_handle_info(handle)
        if info.attributes & (0x10 | 0x400):
            fail(f"not a regular file: {path}")
        fd = msvcrt.open_osfhandle(handle, os.O_RDONLY | os.O_BINARY)
    except BaseException:
        _close_windows_handle(handle)
        raise
    # The descriptor owns the same checked handle. Never reopen the path.
    with os.fdopen(fd, "rb") as stream:
        opened = os.fstat(stream.fileno())
        if not stat.S_ISREG(opened.st_mode) or opened.st_size > limit:
            fail(f"not a regular file or file size exceeds limit: {path}")
        data = stream.read(limit + 1)
        if len(data) > limit:
            fail(f"file size exceeds limit: {path}")
        return data


def safe_directory(path):
    if os.name != "nt":
        try:
            fd = _posix_open_path(path, directory=True)
        except OSError:
            fail(f"unsafe directory: {path}")
        try:
            if os.fstat(fd).st_mode & 0o022:
                fail(f"directory allows group or other writes: {path}", "NeedsClarification")
        finally:
            os.close(fd)
        return
    handle = _pin_windows_directory(path)
    try:
        _windows_private_directory(path)
    finally:
        _close_windows_handle(handle)


def trusted_root_identity(path):
    """Bind a selected trust root and reject rename-capable lower-trust ancestors."""
    if os.name == "nt":
        safe_directory(path)
        return _repository_identity(path)
    flags = os.O_RDONLY | os.O_DIRECTORY | getattr(os, "O_NOFOLLOW", 0)
    fd = os.open("/", flags)
    try:
        for component in ("", *path.parts[1:]):
            if component:
                next_fd = os.open(component, flags, dir_fd=fd)
                os.close(fd)
                fd = next_fd
            opened = os.fstat(fd)
            sticky_root = opened.st_uid == 0 and bool(opened.st_mode & stat.S_ISVTX)
            if (not stat.S_ISDIR(opened.st_mode) or opened.st_uid not in (0, os.geteuid()) or
                    (opened.st_mode & 0o022 and not sticky_root)):
                fail("selected trust root has a replaceable ancestor", "NeedsClarification")
        return [opened.st_dev, opened.st_ino]
    finally:
        os.close(fd)


def has_link_component(path):
    if ".." in path.parts:
        return True
    for component in (path, *path.parents):
        if component.is_symlink() or (hasattr(component, "is_junction") and component.is_junction()):
            return True
    return False


def git_executable():
    if os.name != "nt":
        override = os.environ.get("CONSTITUTION_GIT")
        candidates = [Path("/usr/bin/git"), Path("/opt/homebrew/bin/git"), Path("/usr/local/bin/git")]
        if override:
            candidates = [p for p in candidates if str(p) == override]
        for candidate in candidates:
            if not candidate.is_absolute() or has_link_component(candidate):
                continue
            try:
                info = candidate.lstat()
            except OSError:
                continue
            if (not stat.S_ISREG(info.st_mode) or info.st_mode & 0o022 or
                    info.st_uid not in (0, os.geteuid())):
                continue
            trusted_root_identity(candidate.parent)
            return str(candidate)
        fail("operator-trusted absolute Git executable is unavailable", "NeedsClarification")
    # Windows process search includes locations outside PATH. Never pass a
    # bare executable name while processing repository-controlled content.
    override = os.environ.get("CONSTITUTION_GIT")
    candidates = [Path(root) / "Git" / folder / "git.exe"
                  for root in ("C:/Program Files", "C:/Program Files (x86)") for folder in ("cmd", "bin")]
    if override:
        candidates = [p for p in candidates if p == Path(override)]
    for candidate in candidates:
        if not candidate.is_absolute() or has_link_component(candidate):
            continue
        try:
            info = candidate.lstat()
        except OSError:
            continue
        if not stat.S_ISREG(info.st_mode) or info.st_file_attributes & 0x400:
            continue
        # Windows installation directories can grant TrustedInstaller full
        # control. Its fixed service SID is OS-trusted, unlike arbitrary SIDs.
        _windows_private_directory(candidate.parent, {
            "S-1-5-80-956008885-3418522649-1831038044-1853292631-2271478464"})
        return str(candidate)
    fail("operator-trusted absolute Git executable is unavailable", "NeedsClarification")


def git_value(repo, *args):
    allowed = {
        ("rev-parse", "--show-toplevel"),
        ("rev-parse", "--is-inside-work-tree"),
        ("rev-parse", "HEAD"),
        ("rev-parse", "--is-shallow-repository"),
        ("remote",),
        ("remote", "get-url", "origin"),
        ("remote", "get-url", "upstream"),
    }
    if args not in allowed or not Path(repo).is_absolute() or has_link_component(Path(repo)):
        fail("unapproved Git provenance command", "NeedsClarification")
    try:
        return subprocess.run([git_executable(), "-C", str(repo), *args], text=True,
                              capture_output=True, check=True).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        fail(f"Git provenance unavailable in {repo}", "NeedsClarification")


def committed_bytes(repo, relative, commit="HEAD", limit=MAX_FILE):
    if (commit != "HEAD" and not COMMIT.fullmatch(commit)) or relative not in (
            "constitution.md", MIRROR.as_posix(), "scripts/config/agentic-workspace-fleet.json"):
        fail("unapproved committed source reference", "NeedsClarification")
    if not Path(repo).is_absolute() or has_link_component(Path(repo)):
        fail("unapproved committed source repository", "NeedsClarification")
    reference = f"{commit}:{relative}"
    try:
        size = int(subprocess.run([git_executable(), "-C", str(repo), "cat-file", "-s", reference],
                                  text=True, capture_output=True, check=True).stdout.strip())
        if size > limit:
            fail("committed source size exceeds limit")
        data = subprocess.run([git_executable(), "-C", str(repo), "show", "--no-textconv",
                               "--no-ext-diff", reference],
                              capture_output=True, check=True).stdout
        if len(data) > limit:
            fail("committed source size exceeds limit")
        return data
    except (OSError, subprocess.CalledProcessError, ValueError):
        fail(f"committed source unavailable in {repo}", "NeedsClarification")


def matches_committed(worktree, committed):
    # Windows checkout may convert LF in a Git blob to CRLF in the worktree.
    return worktree == committed or worktree.replace(b"\r\n", b"\n") == committed


def active_markdown_lines(data):
    try:
        text = data.decode("utf-8")
    except UnicodeError:
        fail("constitution source is not UTF-8", "NeedsClarification")
    if "\ue000" in text or "\ue001" in text:
        fail("unsupported Markdown control character", "NeedsClarification")
    if "\t" in text:
        fail("tab indentation needs explicit Markdown review", "NeedsClarification")
    active = []
    comment = False
    fence = None
    code_ticks = None
    code_content = ""
    code_start_line = None
    pending = []
    for line_number, source in enumerate(text.splitlines(), 1):
        if len(source) > 8192:
            fail("constitution line exceeds parser limit", "NeedsClarification")
        line = source
        if fence is not None:
            if re.match(r"^ {0,3}" + re.escape(fence[0]) + "{" + str(fence[1]) + r",}\s*$", line):
                fence = None
            continue
        if code_ticks is None:
            # Keep comment-looking literals inside same-line code spans intact.
            characters = list(line)
            span_end = None
            width = None
            position = 0
            while position < len(characters):
                if characters[position] != "`":
                    position += 1
                    continue
                end = position + 1
                while end < len(characters) and characters[end] == "`":
                    end += 1
                if width is None:
                    width, span_end = end - position, end
                elif end - position == width:
                    for masked in range(span_end, position):
                        if characters[masked] == "<":
                            characters[masked] = "\ue000"
                        elif characters[masked] == ">":
                            characters[masked] = "\ue001"
                    width, span_end = None, None
                position = end
            line = "".join(characters)
        elif "<!--" in line or "-->" in line:
            fail("comment marker inside multiline code span needs review", "NeedsClarification")
        if comment:
            end = line.find("-->")
            if "--" in line[:end if end >= 0 else None]:
                fail("malformed Markdown comment needs review", "NeedsClarification")
            if end < 0:
                continue
            line = line[end + 3:]
            comment = False
        while "<!--" in line:
            start = line.find("<!--")
            end = line.find("-->", start + 4)
            body = line[start + 4:end if end >= 0 else None]
            if body.startswith((">", "-")) or "--" in body or (end >= 0 and body.endswith("-")):
                fail("malformed Markdown comment needs review", "NeedsClarification")
            if end < 0:
                line = line[:start]
                comment = True
                break
            line = line[:start] + line[end + 3:]
        line = line.replace("\ue000", "<").replace("\ue001", ">")
        if code_ticks is None:
            if re.match(r"^\s*(?:[-+*]|\d+[.)])\s+[`~]{3,}", line):
                fail("nested Markdown fence needs explicit review", "NeedsClarification")
            opening = re.match(r"^ {0,3}(`{3,}|~{3,})", line)
            if opening:
                if opening.group(1)[0] == "`" and "`" in line[opening.end():]:
                    fail("backtick fence info string is ambiguous", "NeedsClarification")
                fence = (opening.group(1)[0], len(opening.group(1)))
                continue
            # A quote can have unprefixed lazy continuation lines.
            if re.match(r"^ {0,3}>", line):
                fail("blockquote is unsupported in normative constitution source", "NeedsClarification")
            if re.match(r"^( {4}|\t)", line):
                # This may be active list continuation text, not code.
                if re.search(r"\bMUST\b", line):
                    fail("indented MUST rule needs explicit Markdown review", "NeedsClarification")
                continue
        normal = []
        index = 0
        while index < len(line):
            if line[index] == "`":
                end = index + 1
                while end < len(line) and line[end] == "`":
                    end += 1
                width = end - index
                if code_ticks is None:
                    if normal:
                        pending.append(("".join(normal), False))
                        normal = []
                    code_ticks = width
                    code_content = ""
                    code_start_line = line_number
                elif code_ticks == width:
                    rendered_code = " ".join(code_content.split())
                    if re.search(r"\bMUST\b", rendered_code):
                        fail("MUST inside code span needs explicit review", "NeedsClarification")
                    pending.append((rendered_code, True))
                    code_ticks = None
                else:
                    code_content += line[index:end]
                index = end
            else:
                if code_ticks is None:
                    normal.append(line[index])
                else:
                    code_content += line[index]
                index += 1
        if normal:
            pending.append(("".join(normal), False))
        if code_ticks is not None:
            code_content += " "
            continue
        # Type-1 raw HTML may start with a bare '<script' before its '>'.
        # No raw HTML is part of the supported normative grammar.
        plain = "".join(part for part, is_code in pending if not is_code)
        # Reference definitions may contain non-rendered multiline titles;
        # link labels can split a visible MUST token. Both are outside the
        # deliberately narrow grammar used for inherited rules.
        if (re.match(r"^ {0,3}\[[^]]+\]:", plain) or
                "](" in plain or "][" in plain):
            fail("Markdown links or references need explicit review", "NeedsClarification")
        if re.search(r"<\s*/?\s*(?:script|pre|style|textarea)(?:\s|>|$)", plain, re.IGNORECASE):
            fail("raw HTML block needs explicit review", "NeedsClarification")
        if re.match(r"^ {0,3}<[!/?A-Za-z]", plain) or re.search(r"(?<![A-Za-z0-9_])<[/!]?[A-Za-z][^>]*>", plain):
            fail("raw HTML is unsupported in normative constitution source", "NeedsClarification")
        line = "".join(part for part, _ in pending)
        if ((line.startswith("# ") or line.startswith("## ") or line.startswith("### ") or
             VERSION.fullmatch(line)) and line != plain):
            fail("constitution structure inside code span needs review", "NeedsClarification")
        if re.search(r"\bMUST\b", line) and not re.search(r"\bMUST\b", plain):
            fail("MUST split by code span needs explicit review", "NeedsClarification")
        if "~~" in line:
            fail("strikethrough needs explicit Markdown review", "NeedsClarification")
        # A visible keyword split by entities or emphasis must not disappear
        # from the inherited rule set through source-level tokenization.
        rendered = html.unescape(line).replace("*", "").replace("_", "")
        if re.search(r"\bMUST\b", rendered) and not re.search(r"\bMUST\b", line):
            fail("rendered MUST rule needs explicit Markdown review", "NeedsClarification")
        if line.strip():
            active.append(line.strip())
        pending = []
    if code_ticks is not None:
        fail(f"unclosed code span opened at line {code_start_line}", "NeedsClarification")
    if comment or fence is not None:
        fail("unclosed inactive Markdown construct", "NeedsClarification")
    return active


def normative_must_rules(data):
    return [line for line in active_markdown_lines(data) if re.search(r"\bMUST\b", line)]


def verify_local_row(row, entries, repo, workspace_root):
    """Only explicit, unambiguous local rows may replace origin verification."""
    repo_id = row.get("id")
    if (row.get("registrationMode") != "LocalRegistered" or
            not isinstance(repo_id, str) or not repo_id or repo_id != repo_id.strip() or
            any(row.get(k) not in (None, "") for k in ("remote", "upstreamUrl", "upstream")) or
            row.get("externalKind") not in (None, "Manual") or git_value(repo, "remote")):
        fail("local registration requires an ID and no remotes or fork", "NeedsClarification")
    active = [r for r in entries if isinstance(r, dict) and r.get("active") is True]
    def same_path(r):
        path = r.get("path")
        return isinstance(path, str) and Path(os.path.normpath(workspace_root / path)) == repo
    if (sum(r.get("id") == repo_id for r in active) != 1 or
            sum(same_path(r) for r in active) != 1):
        fail("local repository ID or path is ambiguous", "NeedsClarification")


def verify_registration(repo, level0_root, workspace_root, obj):
    if level0_root is None or not level0_root.is_absolute() or has_link_component(level0_root):
        fail("trusted Level-0 root must be supplied separately", "NeedsClarification")
    if workspace_root is None or not workspace_root.is_absolute() or has_link_component(workspace_root):
        fail("trusted workspace root must be supplied separately", "NeedsClarification")
    safe_directory(level0_root)
    safe_directory(workspace_root)
    level0_identity = trusted_root_identity(level0_root)
    workspace_identity = trusted_root_identity(workspace_root)
    relative = Path("scripts/config/agentic-workspace-fleet.json")
    registry = level0_root / relative
    if has_link_component(registry):
        fail("Level-0 registry path traverses a symlink", "NeedsClarification")
    registry_bytes = safe_file(registry, MIB)
    if registry_bytes is None:
        fail("Level-0 repository registry missing", "NeedsClarification")
    try:
        entries = json.loads(registry_bytes)["targets"]
    except (ValueError, KeyError, TypeError):
        fail("invalid Level-0 repository registry", "NeedsClarification")
    if not isinstance(entries, list):
        fail("invalid Level-0 repository registry", "NeedsClarification")
    local = obj["repositoryMode"] == "LocalRegistered"
    revision = git_value(level0_root, "rev-parse", "HEAD")
    if local and (revision != obj.get("registryCommit") or
                  Path(git_value(level0_root, "rev-parse", "--show-toplevel")).resolve() != level0_root.resolve()):
        fail("trusted registry root or commit differs", "NeedsClarification")
    if not matches_committed(registry_bytes, committed_bytes(level0_root, relative.as_posix(), revision, limit=MIB)):
        fail("Level-0 registry has uncommitted changes", "NeedsClarification")
    matching = []
    for row in entries:
        if not isinstance(row, dict) or row.get("active") is not True or row.get("level") != obj["level"]:
            continue
        path = row.get("path")
        if not isinstance(path, str) or Path(path).is_absolute() or ".." in Path(path).parts:
            continue
        expected = workspace_root / path
        if repo == expected and not has_link_component(expected):
            matching.append(row)
    if len(matching) != 1:
        fail("repository level or path is not uniquely registered", "NeedsClarification")
    row = matching[0]
    if Path(git_value(repo, "rev-parse", "--show-toplevel")).resolve() != repo.resolve():
        fail("repository Git top-level differs from trusted workspace path", "NeedsClarification")
    if local:
        verify_local_row(row, entries, repo, workspace_root)
        if obj.get("repositoryId") != row.get("id"):
            fail("local repository ID differs from registry", "NeedsClarification")
    validated_origin = None if local else git_value(repo, "remote", "get-url", "origin")
    if not local and validated_origin != row.get("remote"):
        fail("repository origin differs from Level-0 registry", "NeedsClarification")
    validated_upstream = None
    if obj["repositoryMode"] == "ExternalRegistered":
        kind = obj.get("externalKind")
        if kind not in ("Fork", "Manual"):
            fail("external repository kind missing", "NeedsClarification")
        if kind == "Fork":
            upstream = obj.get("upstreamUrl")
            validated_upstream = git_value(repo, "remote", "get-url", "upstream")
            if not isinstance(upstream, str) or not upstream or validated_upstream != upstream:
                fail("fork upstream differs from approved context", "NeedsClarification")
    declared_parent = Path(obj["parent"]["path"])
    parent_path = (level0_root if obj["level"] == 1 else repo.parent) / ROOT
    parent_row = None
    validated_parent_origin = None
    if obj["level"] == 1:
        if declared_parent != parent_path:
            fail("Level-1 parent must be selected Level-0 constitution", "NeedsClarification")
        parent_identity = trusted_root_identity(parent_path.parent)
    else:
        parent_rel = Path(row["path"]).parent.as_posix()
        parent_rows = [item for item in entries if isinstance(item, dict) and isinstance(item.get("path"), str)
                       and Path(item["path"]).as_posix() == parent_rel
                       and item.get("level") == 1 and item.get("active") is True]
        expected_parent = repo.parent
        if len(parent_rows) != 1 or declared_parent != parent_path or workspace_root / parent_rel != expected_parent:
            fail("Level-2 parent is not its registered Level-1 repository", "NeedsClarification")
        parent_identity = trusted_root_identity(expected_parent)
        if Path(git_value(expected_parent, "rev-parse", "--show-toplevel")).resolve() != expected_parent.resolve():
            fail("Level-2 parent Git top-level differs from trusted workspace path", "NeedsClarification")
        parent_row = parent_rows[0]
        if local:
            verify_local_row(parent_row, entries, expected_parent, workspace_root)
        else:
            validated_parent_origin = git_value(expected_parent, "remote", "get-url", "origin")
        if not local and validated_parent_origin != parent_row.get("remote"):
            fail("Level-1 parent origin differs from registry", "NeedsClarification")
    registry_commit = git_value(level0_root, "rev-parse", "HEAD")
    if (revision != registry_commit or trusted_root_identity(level0_root) != level0_identity or
            trusted_root_identity(workspace_root) != workspace_identity or
            trusted_root_identity(parent_path.parent) != parent_identity):
        fail("selected trust root changed during validation", "NeedsClarification")
    return {"registryPath": str(registry), "registryCommit": registry_commit,
            "registrySha256": digest(registry_bytes), "workspaceRoot": str(workspace_root),
            "workspaceIdentity": workspace_identity, "level0Identity": level0_identity,
            "parentIdentity": parent_identity, "canonicalLevel0Root": str(level0_root),
            "canonicalRepository": str(repo),
            "repositoryId": row.get("id"), "validatedOrigin": validated_origin,
            "validatedUpstream": validated_upstream, "validatedParentOrigin": validated_parent_origin,
            "registeredRowSha256": digest(json.dumps(row, sort_keys=True, separators=(",", ":")).encode()),
            "parentRowSha256": digest(json.dumps(parent_row, sort_keys=True, separators=(",", ":")).encode())
            if parent_row is not None else None}


def context_from(path, repo, level0_root, workspace_root=None, local_registered=False):
    data = safe_file(path, MAX_CONTEXT)
    if data is None:
        fail("context file missing")
    try:
        obj = json.loads(data)
    except (UnicodeError, json.JSONDecodeError):
        fail("context is not UTF-8 JSON")
    if not isinstance(obj, dict):
        fail("context must be a JSON object", "NeedsClarification")
    if obj.get("schemaVersion") != "1.0" or obj.get("level") not in (0, 1, 2):
        fail("invalid context schema or level", "NeedsClarification")
    if local_registered != (obj.get("repositoryMode") == "LocalRegistered"):
        fail("local mode requires both LocalRegistered and --local-registered", "NeedsClarification")
    if local_registered and (type(obj["level"]) is not int or obj["level"] == 0 or
                             obj.get("externalKind") not in (None, "Manual") or obj.get("upstreamUrl")):
        fail("local registration requires a non-fork Level 1 or 2", "NeedsClarification")
    if obj.get("repositoryMode") not in ("ManagedHierarchy", "ExternalRegistered", "LocalRegistered"):
        fail("repository mode missing", "NeedsClarification")
    for key in ("projectName", "purpose", "audience", "ratified"):
        if not isinstance(obj.get(key), str) or not obj[key].strip():
            fail(f"context field missing: {key}", "NeedsClarification")
    try:
        dt.date.fromisoformat(obj["ratified"])
    except ValueError:
        fail("invalid ratification date")
    if obj["level"] > 0:
        parent = obj.get("parent")
        if not isinstance(parent, dict):
            fail("parent binding missing", "NeedsClarification")
        if not isinstance(parent.get("path"), str) or not Path(parent["path"]).is_absolute():
            fail("absolute parent path required", "NeedsClarification")
        if not SHA.fullmatch(str(parent.get("sha256", ""))) or not COMMIT.fullmatch(str(parent.get("commit", ""))):
            fail("parent hash and commit required", "NeedsClarification")
        obj["verifiedRegistration"] = verify_registration(repo, level0_root, workspace_root, obj)
        parent_path = (level0_root if obj["level"] == 1 else repo.parent) / ROOT
        if has_link_component(parent_path):
            fail("parent path traverses a symlink")
        parent_bytes = safe_file(parent_path)
        if parent_bytes is None or digest(parent_bytes) != parent["sha256"]:
            fail("parent bytes do not match bound hash")
        try:
            head = git_value(parent_path.parent, "rev-parse", "HEAD")
            if head != parent["commit"]:
                fail("parent HEAD or committed bytes do not match binding")
            tracked = committed_bytes(parent_path.parent, "constitution.md", head)
        except (OSError, subprocess.CalledProcessError):
            fail("parent commit is not available in its repository")
        if head != parent["commit"] or not matches_committed(parent_bytes, tracked):
            fail("parent HEAD or committed bytes do not match binding")
        obj["_parentMustRules"] = normative_must_rules(parent_bytes)
    elif obj.get("parent"):
        fail("level 0 cannot declare a parent")
    if obj["level"] == 2:
        facts = obj.get("projectFacts")
        needed = ("runtime", "build", "test", "documentationAndA11y", "security", "agentSurfaces")
        if not isinstance(facts, dict) or any(not isinstance(facts.get(k), str) or not facts[k].strip() for k in needed):
            fail("level 2 project facts incomplete", "NeedsClarification")
    obj["_contextSha256"] = digest(data)
    return obj


def legacy_commit(repo, root, ctx):
    """Only a registered, committed pair with no prior marker can be adopted."""
    if ctx["level"] != 2 or not ctx.get("verifiedRegistration"):
        fail("adoption requires a registered Level 2 repository")
    if re.search(rb"<!--[ \t]*constitution-governance", root, re.I):
        fail("existing provenance cannot be adopted", "NeedsClarification")
    if git_value(repo, "rev-parse", "--is-shallow-repository") != "false":
        fail("adoption requires full local history", "NeedsClarification")
    head = git_value(repo, "rev-parse", "HEAD")
    if not COMMIT.fullmatch(head) or any(
            not matches_committed(root, committed_bytes(repo, name, head))
            for name in (ROOT.as_posix(), MIRROR.as_posix())):
        fail("legacy pair differs from committed source", "NeedsClarification")
    # Inspect only the two fixed paths. Do not follow replacement objects or diff helpers.
    try:
        log = subprocess.run([git_executable(), "--no-replace-objects", "-C", str(repo), "log",
                              "--no-textconv", "--no-ext-diff", "--full-history", "--format=%H",
                              "-1", "-G<!--[[:blank:]]*constitution-governance", "-i", head,
                              "--", ROOT.as_posix(), MIRROR.as_posix()],
                             capture_output=True, check=True, timeout=30)
    except (OSError, subprocess.SubprocessError):
        fail("legacy history unavailable", "NeedsClarification")
    if log.stdout.strip():
        fail("prior provenance in legacy history", "NeedsClarification")
    return head


def validate_structure(data, ctx):
    if len(data) > MIB:
        fail("candidate size exceeds limit")
    try:
        text = data.decode("utf-8")
    except UnicodeError:
        fail("candidate is not UTF-8")
    if "\x00" in text or MARKER in text:
        fail("candidate size or encoding invalid")
    if re.search(r"\[[A-Z][A-Z0-9_]+\]", text):
        fail("unresolved template placeholder")
    lines = active_markdown_lines(data)
    if not lines or not lines[0].startswith("# ") or lines.count("## Governance") != 1 or not any(line.startswith("### ") for line in lines):
        fail("constitution sections missing")
    versions = [VERSION.fullmatch(line) for line in lines if VERSION.fullmatch(line)]
    if len(versions) != 1:
        fail("version or dates missing")
    match = versions[0]
    try:
        dates = [dt.date.fromisoformat(x) for x in match.groups()[3:]]
    except ValueError:
        fail("invalid constitution date")
    if dates[0].isoformat() != ctx["ratified"] or dates[1] < dates[0]:
        fail("constitution dates conflict with context")
    return tuple(int(x) for x in match.groups()[:3]), set(lines)


def validate_candidate(data, ctx):
    version, active_lines = validate_structure(data, ctx)
    if ctx["level"] > 0:
        required = ctx["_parentMustRules"]
        missing = [line for line in required if line not in active_lines]
        if missing:
            fail("candidate omits inherited MUST rules", "NeedsClarification")
    for addendum in ctx.get("addenda", []):
        if any(line not in active_lines for line in addendum["mustRules"]):
            fail(f"candidate omits MUST rules from {addendum['presetId']}", "NeedsClarification")
    return version


def marker(ctx):
    parent = ctx.get("parent")
    registration = ctx.get("verifiedRegistration")
    binding = {"schemaVersion": "1.0", "contextSha256": ctx["_contextSha256"],
               "level": ctx["level"], "repositoryMode": ctx["repositoryMode"],
               "parent": {"sha256": parent["sha256"], "commit": parent["commit"]} if parent else None,
               "projectName": ctx["projectName"],
               "registration": registration,
               "addenda": [{"presetId": entry["presetId"], "sha256": entry["sha256"],
                            "manifestSha256": entry["manifestSha256"], "file": entry["file"]}
                           for entry in ctx.get("addenda", [])]}
    raw = json.dumps(binding, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode("ascii")
    encoded = base64.urlsafe_b64encode(raw).decode("ascii").rstrip("=")
    return (MARKER + encoded + " -->\n").encode("ascii")


def approval_digest(repo, operation, ctx, candidate, root, memory):
    binding = {"schemaVersion": "1.0", "repository": os.path.realpath(repo),
               "repositoryIdentity": ctx.get("_repoIdentity"),
               "operation": operation, "contextSha256": ctx["_contextSha256"],
               "candidateSha256": digest(candidate), "markerSha256": digest(marker(ctx)),
               "rootSha256": digest(root) if root is not None else None,
               "memorySha256": digest(memory) if memory is not None else None}
    return digest(json.dumps(binding, sort_keys=True, separators=(",", ":")).encode("utf-8"))


def pair(repo):
    for folder in (repo, repo / ".specify", repo / ".specify/memory"):
        safe_directory(folder)
    return safe_file(repo / ROOT), safe_file(repo / MIRROR)


def manifest_scalar(value):
    value = value.strip()
    if value.startswith('"'):
        match = re.fullmatch(r'("(?:[^"\\]|\\.)*")(?:\s+#.*)?', value)
        if not match:
            fail("unsupported preset manifest scalar", "NeedsClarification")
        try:
            parsed = json.loads(match.group(1))
        except json.JSONDecodeError:
            fail("unsupported preset manifest scalar", "NeedsClarification")
    elif value.startswith("'"):
        match = re.fullmatch(r"'((?:[^']|'')*)'(?:\s+#.*)?", value)
        if not match:
            fail("unsupported preset manifest scalar", "NeedsClarification")
        parsed = match.group(1).replace("''", "'")
    else:
        parsed = value.split(" #", 1)[0].strip()
        if not re.fullmatch(r"[A-Za-z0-9._/-]+", parsed):
            fail("unsupported preset manifest scalar", "NeedsClarification")
    if not isinstance(parsed, str) or not parsed:
        fail("invalid preset manifest scalar", "NeedsClarification")
    return parsed


def manifest_flow_mapping(value):
    if not value.startswith("{") or not value.endswith("}"):
        fail("unsupported flow template mapping", "NeedsClarification")
    parts = []
    start = 1
    index = 1
    quote = None
    while index < len(value) - 1:
        char = value[index]
        if quote == '"' and char == "\\":
            index += 2
            continue
        if quote == "'" and char == "'" and index + 1 < len(value) - 1 and value[index + 1] == "'":
            index += 2
            continue
        if char in ("'", '"'):
            if quote is None:
                quote = char
            elif quote == char:
                quote = None
        elif char == "," and quote is None:
            parts.append(value[start:index].strip())
            start = index + 1
        index += 1
    if quote is not None:
        fail("unterminated flow template scalar", "NeedsClarification")
    parts.append(value[start:-1].strip())
    result = {}
    for part in parts:
        match = re.fullmatch(r"([a-z][a-z0-9_-]*):\s*(.+)", part)
        if not match or match.group(1) in result:
            fail("invalid or duplicate flow template field", "NeedsClarification")
        key, raw = match.groups()
        result[key] = manifest_scalar(raw) if key in ("name", "type", "file") else raw
    return result


def manifest_templates(data):
    try:
        lines = data.decode("utf-8").splitlines()
    except UnicodeError:
        fail("installed preset manifest is not UTF-8", "NeedsClarification")
    provides = []
    saw_root = False
    for index, line in enumerate(lines):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if line.startswith((" ", "\t")):
            if not saw_root:
                fail("indented preset manifest root is unsupported", "NeedsClarification")
            continue
        match = re.fullmatch(r"([a-z][a-z0-9_-]*):(?:\s*(.*))?", line)
        if not match:
            fail("unsupported top-level preset manifest syntax", "NeedsClarification")
        saw_root = True
        if match.group(1) == "provides":
            if match.group(2):
                fail("unsupported provides mapping", "NeedsClarification")
            provides.append(index)
    if len(provides) > 1:
        fail("duplicate provides mapping", "NeedsClarification")
    if not provides:
        return []
    start = provides[0] + 1
    end = next((i for i in range(start, len(lines)) if lines[i].strip() and
                not lines[i].lstrip().startswith("#") and not lines[i].startswith(" ")), len(lines))
    section = lines[start:end]
    templates_start = None
    templates_end = None
    current_entry = None
    for i, line in enumerate(section):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if line.startswith("  ") and not line.startswith("   "):
            match = re.fullmatch(r"  ([a-z][a-z0-9_-]*):(?:\s*(.*))?", line)
            if not match:
                fail("unsupported provides entry", "NeedsClarification")
            current_entry = match.group(1)
            if match.group(1) == "templates":
                if templates_start is not None or match.group(2):
                    fail("duplicate or unsupported templates list", "NeedsClarification")
                templates_start = i + 1
            elif templates_start is not None and templates_end is None:
                templates_end = i
        elif templates_start is None and (current_entry is None or not line.startswith("    ")):
            fail("unsupported provides indentation", "NeedsClarification")
    if templates_start is None:
        return []
    body = section[templates_start:templates_end]
    entries = []
    current = None
    for line in body:
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if line.startswith("    - "):
            if current is not None:
                entries.append(current)
            field = line[6:]
            if field.startswith("{"):
                entries.append(manifest_flow_mapping(field))
                current = None
                continue
            current = {}
        elif line.startswith("      ") and not line.startswith("       ") and current is not None:
            field = line[6:]
        else:
            fail("unsupported templates syntax", "NeedsClarification")
        match = re.fullmatch(r"([a-z][a-z0-9_-]*):\s*(.+)", field)
        if not match or match.group(1) in current:
            fail("invalid or duplicate template field", "NeedsClarification")
        key, value = match.groups()
        current[key] = manifest_scalar(value) if key in ("name", "type", "file") else value
    if current is not None:
        entries.append(current)
    if len(entries) > MAX_PRESET_COUNT or any(not all(k in item for k in ("name", "type", "file")) for item in entries):
        fail("incomplete templates list", "NeedsClarification")
    names = [entry["name"] for entry in entries]
    if len(names) != len(set(names)):
        fail("duplicate template name", "NeedsClarification")
    return entries


def installed_addenda(repo):
    base = repo / ".specify/presets"
    if not base.exists():
        if base.is_symlink() or (hasattr(base, "is_junction") and base.is_junction()):
            fail("unsafe preset directory")
        return []
    safe_directory(base)
    items = []
    for item in base.iterdir():
        items.append(item)
        if len(items) > MAX_PRESET_COUNT:
            fail("too many installed preset entries", "NeedsClarification")
    found = []
    total_bytes = 0
    for item in sorted(items):
        if has_link_component(item):
            fail("unsafe preset directory")
        if item.is_dir():
            if item.name == ".cache":
                continue
            manifest = safe_file(item / "preset.yml", MAX_MANIFEST)
            if manifest is None:
                fail("installed preset manifest missing", "NeedsClarification")
            for entry in manifest_templates(manifest):
                if entry["name"] != "constitution-template":
                    continue
                if entry["type"] != "template":
                    fail("constitution addendum has wrong type", "NeedsClarification")
                relative = Path(entry["file"])
                payload_path = item / relative
                if relative.is_absolute() or ".." in relative.parts or has_link_component(payload_path):
                    fail("unsafe constitution addendum path")
                preset_root = os.path.realpath(item)
                canonical_payload = os.path.realpath(payload_path)
                if not canonical_payload.startswith(preset_root + os.sep):
                    fail("constitution addendum escapes installed preset")
                payload = safe_file(Path(canonical_payload), MAX_ADDENDUM)
                if payload is None:
                    fail("constitution addendum missing")
                total_bytes += len(payload)
                if total_bytes > MAX_ADDENDA_TOTAL:
                    fail("installed addenda exceed aggregate size limit")
                normative = normative_must_rules(payload)
                found.append({"presetId": item.name, "manifestSha256": digest(manifest),
                              "file": relative.as_posix(), "sha256": digest(payload), "mustRules": normative})
    return found


def _bound_directory(path, parent_fd=None):
    flags = os.O_RDONLY | getattr(os, "O_DIRECTORY", 0) | getattr(os, "O_NOFOLLOW", 0)
    fd = os.open(path, flags, dir_fd=parent_fd)
    opened = os.fstat(fd)
    if not stat.S_ISDIR(opened.st_mode) or opened.st_mode & 0o022 or opened.st_uid != os.geteuid():
        os.close(fd)
        fail("apply requires a private directory owned by the current user", "NeedsClarification")
    return fd


def _bound_repository(repo):
    """Walk every absolute path component without following a raced symlink."""
    flags = os.O_RDONLY | getattr(os, "O_DIRECTORY", 0) | getattr(os, "O_NOFOLLOW", 0)
    fd = os.open("/", flags)
    try:
        for component in repo.parts[1:]:
            next_fd = os.open(component, flags, dir_fd=fd)
            os.close(fd)
            fd = next_fd
        opened = os.fstat(fd)
        if not stat.S_ISDIR(opened.st_mode) or opened.st_mode & 0o022 or opened.st_uid != os.geteuid():
            fail("apply requires a private repository owned by the current user", "NeedsClarification")
        return fd
    except Exception:
        os.close(fd)
        raise


def _repository_identity(repo):
    if os.name == "nt":
        handle = _pin_windows_directory(repo)
        try:
            return _windows_directory_identity(handle)
        finally:
            _close_windows_handle(handle)
    return trusted_root_identity(repo)


def _bound_file(parent_fd, name):
    try:
        fd = os.open(name, os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0), dir_fd=parent_fd)
    except FileNotFoundError:
        return None
    with os.fdopen(fd, "rb") as stream:
        opened = os.fstat(stream.fileno())
        if not stat.S_ISREG(opened.st_mode) or opened.st_size > MAX_FILE:
            fail("unsafe constitution target")
        data = stream.read(MAX_FILE + 1)
        if len(data) > MAX_FILE:
            fail("constitution target exceeds size limit")
        return data


def _bound_write(parent_fd, name, data):
    fd = os.open(name, os.O_WRONLY | os.O_CREAT | os.O_EXCL | getattr(os, "O_NOFOLLOW", 0),
                 0o600, dir_fd=parent_fd)
    with os.fdopen(fd, "wb") as stream:
        stream.write(data)
        stream.flush()
        os.fsync(stream.fileno())


def _apply_pair_posix(repo, data, current, preflight=None, expected_identity=None):
    if not all(fn in os.supports_dir_fd for fn in (os.open, os.mkdir, os.unlink, os.rmdir, os.rename)):
        fail("descriptor-relative apply is unavailable", "NeedsClarification")
    for folder in (repo, repo / ".specify", repo / ".specify/memory"):
        safe_directory(folder)
    opened = []
    lock_created = False
    lock_fd = None
    cleanup_lock = True
    staged = []
    replaced = []
    lock_name = ".constitution-governance.lock"
    try:
        repo_fd = _bound_repository(repo)
        opened.append(repo_fd)
        opened_repo = os.fstat(repo_fd)
        if expected_identity is not None and [opened_repo.st_dev, opened_repo.st_ino] != expected_identity:
            fail("approved repository identity changed before apply", "NeedsClarification")
        specify_fd = _bound_directory(".specify", repo_fd)
        opened.append(specify_fd)
        memory_fd = _bound_directory("memory", specify_fd)
        opened.append(memory_fd)
        parents = (repo_fd, memory_fd)
        names = (ROOT.name, MIRROR.name)
        if tuple(_bound_file(parents[i], names[i]) for i in range(2)) != current:
            fail("files changed after preview")
        try:
            os.mkdir(lock_name, 0o700, dir_fd=specify_fd)
        except FileExistsError:
            fail("prior or concurrent operation requires inspection", "NeedsClarification")
        lock_created = True
        lock_fd = _bound_directory(lock_name, specify_fd)
        opened.append(lock_fd)
        if preflight:
            preflight()
        for i in range(2):
            stage_name = ".constitution-governance-" + secrets.token_hex(16)
            _bound_write(parents[i], stage_name, data)
            staged.append((parents[i], stage_name))
        for i in range(2):
            if preflight:
                preflight()
            if current[i] is not None:
                _bound_write(lock_fd, f"backup-{i}", current[i])
            if _bound_file(parents[i], names[i]) != current[i]:
                fail("target changed during apply")
            os.replace(staged[i][1], names[i], src_dir_fd=parents[i], dst_dir_fd=parents[i])
            replaced.append(i)
        if tuple(_bound_file(parents[i], names[i]) for i in range(2)) != (data, data):
            fail("post-write mirror mismatch")
        if pair(repo) != (data, data):
            fail("visible constitution pair changed during apply")
    except Exception:
        try:
            if lock_created:
                for i in reversed(replaced):
                    if current[i] is None:
                        os.unlink(names[i], dir_fd=parents[i])
                    else:
                        os.replace(f"backup-{i}", names[i],
                                   src_dir_fd=lock_fd, dst_dir_fd=parents[i])
        except Exception:
            cleanup_lock = False
            raise
        raise
    finally:
        for parent_fd, name in staged:
            try:
                os.unlink(name, dir_fd=parent_fd)
            except FileNotFoundError:
                pass
        if lock_created and cleanup_lock and lock_fd is not None:
            for name in ("backup-0", "backup-1"):
                try:
                    os.unlink(name, dir_fd=lock_fd)
                except FileNotFoundError:
                    pass
            os.rmdir(lock_name, dir_fd=specify_fd)
        for fd in reversed(opened):
            os.close(fd)


def _windows_private_directory(path, additional_trusted=()):
    """Reject directories writable by any SID outside the operator/OS owners."""
    import ctypes
    from ctypes import wintypes
    advapi = ctypes.WinDLL("advapi32", use_last_error=True)
    kernel = ctypes.WinDLL("kernel32", use_last_error=True)

    def sid_string(pointer):
        value = wintypes.LPWSTR()
        convert = advapi.ConvertSidToStringSidW
        convert.argtypes = [ctypes.c_void_p, ctypes.POINTER(wintypes.LPWSTR)]
        convert.restype = wintypes.BOOL
        if not convert(pointer, ctypes.byref(value)):
            fail("cannot inspect Windows directory SID", "NeedsClarification")
        try:
            return value.value
        finally:
            kernel.LocalFree(ctypes.cast(value, ctypes.c_void_p))

    token = wintypes.HANDLE()
    open_token = advapi.OpenProcessToken
    open_token.argtypes = [wintypes.HANDLE, wintypes.DWORD, ctypes.POINTER(wintypes.HANDLE)]
    open_token.restype = wintypes.BOOL
    kernel.GetCurrentProcess.restype = wintypes.HANDLE
    if not open_token(kernel.GetCurrentProcess(), 0x0008, ctypes.byref(token)):
        fail("cannot inspect Windows operator token", "NeedsClarification")
    try:
        length = wintypes.DWORD()
        get_token = advapi.GetTokenInformation
        get_token.argtypes = [wintypes.HANDLE, wintypes.DWORD, ctypes.c_void_p,
                              wintypes.DWORD, ctypes.POINTER(wintypes.DWORD)]
        get_token.restype = wintypes.BOOL
        get_token(token, 1, None, 0, ctypes.byref(length))
        if not length.value or length.value > 65536:
            fail("invalid Windows operator token", "NeedsClarification")
        buffer = ctypes.create_string_buffer(length.value)
        if not get_token(token, 1, buffer, length, ctypes.byref(length)):
            fail("cannot read Windows operator token", "NeedsClarification")
        operator_sid = sid_string(ctypes.c_void_p.from_buffer(buffer).value)
    finally:
        kernel.CloseHandle(token)

    owner = ctypes.c_void_p()
    dacl = ctypes.c_void_p()
    descriptor = ctypes.c_void_p()
    get_security = advapi.GetNamedSecurityInfoW
    get_security.argtypes = [wintypes.LPWSTR, wintypes.DWORD, wintypes.DWORD,
                             ctypes.POINTER(ctypes.c_void_p), ctypes.c_void_p,
                             ctypes.POINTER(ctypes.c_void_p), ctypes.c_void_p,
                             ctypes.POINTER(ctypes.c_void_p)]
    get_security.restype = wintypes.DWORD
    if get_security(str(path), 1, 0x00000005, ctypes.byref(owner), None,
                    ctypes.byref(dacl), None, ctypes.byref(descriptor)) != 0:
        fail(f"cannot inspect Windows directory ACL: {path}", "NeedsClarification")
    try:
        # OWNER_RIGHTS (S-1-3-4) resolves to the already verified owner.
        trusted = {operator_sid, "S-1-5-18", "S-1-5-32-544", "S-1-3-0", "S-1-3-4"}
        trusted.update(additional_trusted)
        if not owner.value or sid_string(owner) not in trusted or not dacl.value:
            fail(f"Windows directory owner or DACL is unsafe: {path}", "NeedsClarification")

        class AclSize(ctypes.Structure):
            _fields_ = [("AceCount", wintypes.DWORD), ("AclBytesInUse", wintypes.DWORD),
                        ("AclBytesFree", wintypes.DWORD)]

        info = AclSize()
        get_info = advapi.GetAclInformation
        get_info.argtypes = [ctypes.c_void_p, ctypes.c_void_p, wintypes.DWORD, wintypes.DWORD]
        get_info.restype = wintypes.BOOL
        if not get_info(dacl, ctypes.byref(info), ctypes.sizeof(info), 2):
            fail(f"cannot inspect Windows ACL entries: {path}", "NeedsClarification")
        get_ace = advapi.GetAce
        get_ace.argtypes = [ctypes.c_void_p, wintypes.DWORD, ctypes.POINTER(ctypes.c_void_p)]
        get_ace.restype = wintypes.BOOL
        write_rights = 0xD0156 | 0x40000000 | 0x10000000
        for index in range(info.AceCount):
            ace = ctypes.c_void_p()
            if not get_ace(dacl, index, ctypes.byref(ace)):
                fail(f"cannot inspect Windows ACL entry: {path}", "NeedsClarification")
            ace_type = ctypes.c_ubyte.from_address(ace.value).value
            if ace_type == 0:  # ACCESS_ALLOWED_ACE
                mask = ctypes.c_uint32.from_address(ace.value + 4).value
                ace_sid = sid_string(ace.value + 8)
                if mask & write_rights and ace_sid not in trusted:
                    fail(f"Windows directory grants lower-trust write access "
                         f"({ace_sid}, mask {mask:#x}): {path}", "NeedsClarification")
            elif ace_type not in (1, 2, 3, 10, 12, 13):
                # Unknown or object-specific allow ACEs cannot be safely evaluated.
                fail(f"unsupported Windows ACL entry: {path}", "NeedsClarification")
    finally:
        kernel.LocalFree(descriptor)


def _pin_windows_directory(path):
    import ctypes
    from ctypes import wintypes
    kernel = ctypes.WinDLL("kernel32", use_last_error=True)
    create = kernel.CreateFileW
    create.argtypes = [wintypes.LPCWSTR, wintypes.DWORD, wintypes.DWORD, wintypes.LPVOID,
                       wintypes.DWORD, wintypes.DWORD, wintypes.HANDLE]
    create.restype = wintypes.HANDLE
    close = kernel.CloseHandle
    close.argtypes = [wintypes.HANDLE]
    close.restype = wintypes.BOOL
    handle = create(str(path), 0x80000000, 0x01 | 0x02, None, 3,
                    0x02000000 | 0x00200000, None)
    if not handle or handle == ctypes.c_void_p(-1).value:
        fail(f"cannot pin Windows directory: {path}", "NeedsClarification")
    try:
        attributes = _windows_handle_info(handle).attributes
        if has_link_component(path) or not attributes & 0x10 or attributes & 0x400:
            fail(f"unsafe Windows directory: {path}", "NeedsClarification")
    except Exception:
        close(handle)
        raise
    return handle


def _close_windows_handle(handle):
    import ctypes
    from ctypes import wintypes
    close = ctypes.WinDLL("kernel32", use_last_error=True).CloseHandle
    close.argtypes = [wintypes.HANDLE]
    close.restype = wintypes.BOOL
    if not close(handle):
        fail("cannot release pinned Windows directory", "NeedsClarification")


def _pin_windows_validation_roots(repo, context_path, level0_root, workspace_root):
    paths = [repo, level0_root, workspace_root]
    # The ancestry loop already pins repo.parent. Level 1 uses level0_root.
    # Never open a directory supplied by unverified context JSON.
    handles = []
    seen = set()
    try:
        for path in paths:
            if path is None or not path.is_absolute():
                continue
            for directory in reversed((path, *path.parents)):
                if directory in seen:
                    continue
                handles.append(_pin_windows_directory(directory))
                seen.add(directory)
        return handles
    except Exception:
        for handle in reversed(handles):
            _close_windows_handle(handle)
        raise


def _windows_handle_info(handle):
    """Use the volume and stable file index of a no-follow directory handle."""
    import ctypes
    from ctypes import wintypes

    class ByHandleFileInformation(ctypes.Structure):
        _fields_ = [("attributes", wintypes.DWORD), ("created", wintypes.FILETIME),
                    ("accessed", wintypes.FILETIME), ("written", wintypes.FILETIME),
                    ("volume", wintypes.DWORD), ("size_high", wintypes.DWORD),
                    ("size_low", wintypes.DWORD), ("links", wintypes.DWORD),
                    ("index_high", wintypes.DWORD), ("index_low", wintypes.DWORD)]

    info = ByHandleFileInformation()
    function = ctypes.WinDLL("kernel32", use_last_error=True).GetFileInformationByHandle
    function.argtypes = [wintypes.HANDLE, ctypes.POINTER(ByHandleFileInformation)]
    function.restype = wintypes.BOOL
    if not function(handle, ctypes.byref(info)):
        fail("cannot bind Windows repository identity", "NeedsClarification")
    return info


def _windows_directory_identity(handle):
    info = _windows_handle_info(handle)
    return [info.volume, info.index_high, info.index_low]


def _apply_pair_windows(repo, data, current, preflight=None, expected_identity=None):
    pinned = []
    try:
        for folder in reversed((repo, *repo.parents)):
            pinned.append(_pin_windows_directory(folder))
        for folder in (repo / ".specify", repo / ".specify/memory"):
            pinned.append(_pin_windows_directory(folder))
        if expected_identity != _windows_directory_identity(pinned[len(repo.parents)]):
            fail("approved Windows repository identity changed", "NeedsClarification")
        _apply_pair_windows_pinned(repo, data, current, preflight, pinned, expected_identity)
    finally:
        for handle in reversed(pinned):
            _close_windows_handle(handle)


def _apply_pair_windows_pinned(repo, data, current, preflight, pinned, expected_identity):
    if _repository_identity(repo) != expected_identity:
        fail("Windows repository path changed after approval", "NeedsClarification")
    lock = repo / ".specify/.constitution-governance.lock"
    if lock.exists() or lock.is_symlink():
        fail("prior or concurrent operation requires inspection", "NeedsClarification")
    try:
        lock.mkdir(mode=0o700)
    except FileExistsError:
        fail("concurrent operation", "NeedsClarification")
    staged = []
    replaced = []
    cleanup_lock = True
    lock_handle = _pin_windows_directory(lock)
    pinned.append(lock_handle)
    try:
        safe_directory(lock)
        observed = pair(repo)
        if observed != current:
            fail("files changed after preview")
        if preflight:
            preflight()
        if _repository_identity(repo) != expected_identity:
            fail("Windows repository path changed during apply", "NeedsClarification")
        for i, relative in enumerate((ROOT, MIRROR)):
            parent = (repo / relative).parent
            safe_directory(parent)
            fd, name = tempfile.mkstemp(prefix=".constitution-governance-", dir=parent)
            if hasattr(os, "fchmod"):
                os.fchmod(fd, 0o600)
            with os.fdopen(fd, "wb") as stream:
                stream.write(data)
                stream.flush()
                os.fsync(stream.fileno())
            staged.append(Path(name))
        for i, relative in enumerate((ROOT, MIRROR)):
            target = repo / relative
            if preflight:
                preflight()
            if _repository_identity(repo) != expected_identity:
                fail("Windows repository path changed during apply", "NeedsClarification")
            if safe_file(staged[i]) != data:
                fail("staged constitution bytes changed during apply")
            if target.is_symlink() or safe_file(target) != current[i]:
                fail("target changed during apply")
            os.replace(staged[i], target)
            replaced.append(i)
        if pair(repo) != (data, data):
            fail("post-write mirror mismatch")
    except Exception:
        try:
            for i in reversed(replaced):
                target = repo / (ROOT, MIRROR)[i]
                if current[i] is None:
                    target.unlink(missing_ok=True)
                else:
                    fd, name = tempfile.mkstemp(prefix=".constitution-governance-rollback-",
                                                dir=target.parent)
                    with os.fdopen(fd, "wb") as stream:
                        stream.write(current[i])
                        stream.flush()
                        os.fsync(stream.fileno())
                    rollback = Path(name)
                    if safe_file(rollback) != current[i]:
                        fail("rollback bytes changed before restoration")
                    os.replace(rollback, target)
            if pair(repo) != current:
                fail("rollback did not restore approved source pair")
        except Exception:
            cleanup_lock = False
            raise
        raise
    finally:
        for staged_file in staged:
            staged_file.unlink(missing_ok=True)
        if cleanup_lock:
            _close_windows_handle(lock_handle)
            pinned.remove(lock_handle)
            lock.rmdir()


def apply_pair(repo, data, current, preflight=None, expected_identity=None):
    if os.name == "nt":
        return _apply_pair_windows(repo, data, current, preflight, expected_identity)
    return _apply_pair_posix(repo, data, current, preflight, expected_identity)


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("operation", choices=("create", "review", "update", "status"))
    parser.add_argument("--repo", required=True, type=Path)
    parser.add_argument("--context", required=True, type=Path)
    parser.add_argument("--level0-root", type=Path,
                        help="Operator-selected trusted Level-0 source checkout, required for levels 1 and 2")
    parser.add_argument("--workspace-root", type=Path,
                        help="Operator-selected trusted workspace root, required for levels 1 and 2")
    parser.add_argument("--local-registered", action="store_true",
                        help="Explicitly confirm LocalRegistered mode for isolated repositories without remotes")
    parser.add_argument("--candidate", type=Path)
    parser.add_argument("--adopt-legacy", action="store_true",
                        help="Explicit update of an unmarked, committed Level 2 pair")
    parser.add_argument("--apply", action="store_true")
    parser.add_argument("--approved-sha256")
    parser.add_argument("--approved-preview-sha256")
    parser.add_argument("--expected-sha256")
    args = parser.parse_args()
    result = {"schemaVersion": "1.0", "operation": args.operation.title(), "result": "Blocked",
              "changedPaths": [], "plannedPaths": [], "issues": []}
    pinned_roots = []
    try:
        if args.adopt_legacy and args.operation != "update":
            fail("--adopt-legacy requires update")
        if not args.repo.is_absolute() or has_link_component(args.repo):
            fail("absolute, non-symlink repository path required")
        repo = args.repo
        if os.name == "nt":
            pinned_roots = _pin_windows_validation_roots(repo, args.context,
                                                         args.level0_root, args.workspace_root)
        approved_repo_identity = _repository_identity(repo)
        ctx = context_from(args.context, repo, args.level0_root, args.workspace_root, args.local_registered)
        ctx["_repoIdentity"] = _repository_identity(repo)
        if ctx["_repoIdentity"] != approved_repo_identity:
            fail("repository changed during validation", "NeedsClarification")
        result.update(level=ctx["level"], repositoryMode=ctx["repositoryMode"], parent=ctx.get("parent"),
                      registration=ctx.get("verifiedRegistration"), contextSha256=ctx["_contextSha256"])
        root, memory = pair(repo)
        result["rootSha256"] = digest(root) if root is not None else None
        result["memorySha256"] = digest(memory) if memory is not None else None
        ctx["addenda"] = installed_addenda(repo)
        result["installedAddenda"] = [{"presetId": entry["presetId"], "sha256": entry["sha256"],
                                       "manifestSha256": entry["manifestSha256"], "file": entry["file"]}
                                      for entry in ctx["addenda"]]
        charter = repo / ".specify/charter"
        if (charter.exists() or charter.is_symlink()) and args.operation in ("create", "update"):
            fail("active Charter writer detected", "NeedsClarification")
        if args.operation == "create" and (root is not None or memory is not None):
            fail("constitution already exists; use review or update")
        if args.operation != "create" and (root is None or memory is None):
            fail("constitution pair incomplete", "NeedsClarification")
        if root is not None:
            if root != memory:
                fail("constitution mirrors differ", "NeedsClarification")
            if args.adopt_legacy:
                if args.expected_sha256 != digest(root):
                    fail("legacy adoption requires the current constitution hash")
                result["legacyCommit"] = legacy_commit(repo, root, ctx)
                # The unmarked baseline predates parent/addendum enforcement. Only the
                # replacement is eligible for a marker and must pass all current rules.
                old_version, _ = validate_structure(root, ctx)
            else:
                if not root.endswith(marker(ctx)):
                    fail("constitution provenance missing or drifted", "NeedsClarification")
                old_version = validate_candidate(root[:-len(marker(ctx))], ctx)
        if args.operation in ("create", "update"):
            if not args.candidate:
                fail("candidate required")
            candidate = safe_file(args.candidate, MIB)
            if candidate is None:
                fail("candidate missing")
            new_version = validate_candidate(candidate, ctx)
            if args.operation == "update":
                if args.adopt_legacy and not set(normative_must_rules(root)).issubset(
                        active_markdown_lines(candidate)):
                    fail("adoption omits existing MUST rules", "NeedsClarification")
                if new_version <= old_version:
                    fail("version must increase")
            operation = args.operation
            if args.adopt_legacy:
                result["operation"] = "AdoptLegacy"
                operation = "adopt-legacy:" + result["legacyCommit"]
            result["candidateSha256"] = digest(candidate)
            result["approvalSha256"] = approval_digest(repo, operation, ctx, candidate, root, memory)
            result["plannedPaths"] = [str(ROOT), str(MIRROR)]
            if args.apply:
                if not SHA.fullmatch(args.approved_sha256 or "") or args.approved_sha256 != digest(candidate):
                    fail("approved candidate hash mismatch")
                if args.approved_preview_sha256 != result["approvalSha256"]:
                    fail("approved preview binding mismatch")
                if args.operation == "update" and args.expected_sha256 != digest(root):
                    fail("current constitution hash mismatch")
                if ctx["level"] > 0 and digest(safe_file((args.level0_root if ctx["level"] == 1 else repo.parent) / ROOT)) != ctx["parent"]["sha256"]:
                    fail("parent changed before apply")
                payload = candidate.rstrip(b"\n") + b"\n\n" + marker(ctx)
                def preflight():
                    observed = context_from(args.context, repo, args.level0_root, args.workspace_root, args.local_registered)
                    observed["_repoIdentity"] = _repository_identity(repo)
                    if observed != {key: value for key, value in ctx.items() if key != "addenda"}:
                        fail("context or registration changed during apply")
                    if installed_addenda(repo) != ctx["addenda"]:
                        fail("installed addenda changed during apply")
                    observed["addenda"] = ctx["addenda"]
                    if args.adopt_legacy and legacy_commit(repo, root, observed) != result["legacyCommit"]:
                        fail("legacy source changed during apply")
                    if approval_digest(repo, operation, observed, candidate, root, memory) != args.approved_preview_sha256:
                        fail("approved target or state changed during apply")
                apply_pair(repo, payload, (root, memory), preflight, ctx["_repoIdentity"])
                result["changedPaths"] = result["plannedPaths"]
                result["rootSha256"] = result["memorySha256"] = digest(payload)
        elif args.apply or args.candidate:
            fail("read-only operation accepts neither candidate nor apply")
        result["result"] = "Pass"
    except Rejected as exc:
        result["result"] = exc.result
        result["issues"].append(str(exc))
    except (OSError, ValueError) as exc:
        result["issues"].append(f"I/O or data error: {exc}")
    finally:
        for handle in reversed(pinned_roots):
            _close_windows_handle(handle)
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if result["result"] == "Pass" else 1


if __name__ == "__main__":
    sys.exit(main())
