#!/usr/bin/env python3
"""Evidence validators and anchored State writes for autonomous delivery."""

from __future__ import annotations

import argparse
import errno
import hashlib
import json
import os
import re
import stat
import subprocess
import sys
import uuid
from pathlib import Path, PurePosixPath


class EvidenceError(Exception):
    def __init__(self, code: str, message: str, exit_code: int = 2) -> None:
        super().__init__(message)
        self.code = code
        self.exit_code = exit_code


def fail(code: str, message: str, exit_code: int = 2) -> None:
    raise EvidenceError(code, message, exit_code)


def confined_file(root, name):
    """Use a canonical directory and one literal child. Never descend via a link."""
    directory = os.path.realpath(root)
    leaf = os.path.basename(name)
    if not leaf or leaf != name or leaf in (".", "..") or ":" in leaf or "\\" in leaf:
        fail("AEI005", "expected a single evidence filename")
    candidate = os.path.join(directory, leaf)
    resolved = os.path.realpath(candidate)
    if resolved != candidate or os.path.commonpath([directory, resolved]) != directory:
        raise EvidenceError("AEI005", "evidence path crosses its selected directory")
    return Path(resolved)


def selected_file(value):
    """Operator selects the directory independently of any names in the returned JSON."""
    parent, leaf = os.path.split(value)
    return confined_file(parent or os.curdir, leaf)


def file_bytes(path):
    selected = selected_file(path)
    directory = os.path.realpath(selected.parent)
    filename = os.path.realpath(selected)
    if not filename.startswith(directory.rstrip(os.sep) + os.sep):
        raise EvidenceError("AEI005", "evidence leaves selected directory")
    if os.name == "posix":
        # Pin the trusted directory before opening a single non-link file.
        parent_root = os.path.realpath(selected.parent.parent)
        if not directory.startswith(parent_root.rstrip(os.sep) + os.sep):
            raise EvidenceError("AEI005", "invalid parent of evidence directory")
        parent = os.open(directory, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
        try:
            leaf = os.path.basename(filename)
            if leaf in ("", ".", "..") or "/" in leaf or leaf != selected.name:
                raise EvidenceError("AEI005", "invalid final evidence component")
            fd = os.open(leaf, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=parent)
        finally:
            os.close(parent)
    else:
        fd = os.open(filename, os.O_RDONLY | os.O_BINARY)
    with os.fdopen(fd, "rb") as stream:
        if not stat.S_ISREG(os.fstat(stream.fileno()).st_mode):
            fail("AEI005", "evidence must be a regular file")
        return stream.read()


def normalized_bytes(path: Path) -> bytes:
    return normalize(file_bytes(path))


def normalize(raw: bytes) -> bytes:
    if raw.startswith(b"\xef\xbb\xbf"):
        raw = raw[3:]
    text = raw.decode("utf-8", errors="strict")
    if "\x00" in text:
        fail("AEI002", "binary NUL is not supported")
    return text.replace("\r\n", "\n").replace("\r", "\n").encode("utf-8")


def normalized_hash(path: Path) -> str:
    return hashlib.sha256(normalized_bytes(path)).hexdigest()


def load_json(path: Path, label: str) -> dict:
    try:
        data = json.loads(normalized_bytes(path).decode("utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        fail("AEI002", f"{label} is not strict UTF-8 JSON: {exc}")
    if not isinstance(data, dict):
        fail("AEI002", f"{label} root must be an object")
    return data


def require_text(data: dict, key: str, label: str) -> str:
    value = data.get(key)
    if not isinstance(value, str) or not value.strip():
        fail("AEI003", f"{label}.{key} must be a non-empty string")
    return value.strip()


def run_git(repo: Path, *arguments: str) -> str:
    result = subprocess.run(
        ["git", "-C", str(repo), *arguments],
        check=False,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    if result.returncode != 0:
        fail("AEI004", f"git {' '.join(arguments)} failed: {result.stderr.strip()}")
    return result.stdout


def run_git_bytes(repo: Path, *arguments: str) -> bytes:
    result = subprocess.run(
        ["git", "-C", str(repo), *arguments],
        check=False,
        capture_output=True,
    )
    if result.returncode != 0:
        fail(
            "AEI004",
            f"git {' '.join(arguments)} failed: "
            + result.stderr.decode("utf-8", errors="replace").strip(),
        )
    return result.stdout


def relative_path(repo: Path, value: str) -> tuple[str, Path]:
    candidate = PurePosixPath(value.replace("\\", "/"))
    if candidate.is_absolute() or not candidate.parts or ".." in candidate.parts:
        fail("AEI005", f"path must be repository-relative without traversal: {value}")
    normalized = candidate.as_posix()
    if normalized in (".", ""):
        fail("AEI005", f"path must name a file: {value}")
    path = repo.joinpath(*candidate.parts)
    resolved_repo = repo.resolve()
    resolved_path = path.resolve(strict=False)
    if resolved_path != resolved_repo and resolved_repo not in resolved_path.parents:
        fail("AEI005", f"path escapes repository: {value}")
    return normalized, path


def git_state(repo: Path) -> tuple[str, str]:
    tree = run_git(repo, "write-tree").strip()
    status = run_git(repo, "status", "--porcelain=v1", "--untracked-files=all", "--ignored")
    return tree, hashlib.sha256(status.encode("utf-8")).hexdigest()


def validate_text_bytes(
    raw: bytes, label: str, allowed_raw_hash: str = "", *, staged: bool = False
) -> bool:
    if b"\x00" in raw:
        return False
    try:
        text = raw.decode("utf-8-sig", errors="strict")
    except UnicodeDecodeError as exc:
        fail("AEI006", f"{label} is neither UTF-8 text nor detected binary: {exc}")
    normalized = text.replace("\r\n", "\n").replace("\r", "\n")
    for number, line in enumerate(normalized.split("\n"), 1):
        if line.endswith((" ", "\t")):
            if allowed_raw_hash:
                actual_raw_hash = hashlib.sha256(raw).hexdigest()
                if actual_raw_hash != allowed_raw_hash:
                    fail(
                        "AEI009",
                        f"historical whitespace allowance hash mismatch: {label}",
                    )
                return True
            fail("AEI007", f"trailing whitespace: {label}:{number}")
    # A byte-preserved historical snapshot may contain blank-at-EOF without
    # trailing spaces. Consume the same exact raw-hash allowance for that case;
    # otherwise Git's staged check must still reject it. No active-file or
    # path-wide exemption is introduced.
    if allowed_raw_hash and normalized.endswith("\n\n"):
        if hashlib.sha256(raw).hexdigest() != allowed_raw_hash:
            fail("AEI009", f"historical whitespace allowance hash mismatch: {label}")
        return True
    # Git's text diagnostics use ':' between path and line. Since ':' is also
    # legal in a POSIX path, check this staged condition against the exact
    # index bytes before any diagnostic can be suppressed for another file.
    if staged and normalized.endswith("\n\n"):
        fail("AEI010", f"unapproved staged blank line at EOF: {label}")
    return False


def validate_text_whitespace(
    path: Path, label: str, allowed_raw_hash: str = ""
) -> bool:
    return validate_text_bytes(path.read_bytes(), label, allowed_raw_hash)


def git_nul_fields(repo: Path, *arguments: str) -> list[str]:
    # Git quotes names in line-oriented output; text mode also translates CR.
    # Keep the byte/NUL boundary until each filesystem name is decoded.
    raw = run_git_bytes(repo, *arguments)
    if raw and not raw.endswith(b"\0"):
        fail("AEI004", "incomplete NUL-delimited Git inventory")
    return [os.fsdecode(field) for field in raw.split(b"\0")[:-1]]


def staged_name_status(repo: Path) -> dict[str, str]:
    fields = git_nul_fields(
        repo,
        "diff",
        "--cached",
        "--name-status",
        "--no-renames",
        "-z",
        "HEAD",
        "--",
    )
    result: dict[str, str] = {}
    index = 0
    while index < len(fields) and fields[index]:
        status = fields[index]
        index += 1
        if index >= len(fields):
            fail("AEI004", "incomplete staged path status")
        result[fields[index]] = status[0]
        index += 1
    return result


def staged_file_mode(repo: Path, path_text: str) -> str:
    raw = run_git_bytes(repo, "ls-files", "--stage", "-z", "--", path_text)
    entries = [entry for entry in raw.split(b"\0") if entry]
    if len(entries) != 1:
        fail("AEI005", f"intended staged path has no unique stage-0 index entry: {path_text}")
    metadata, separator, _ = entries[0].partition(b"\t")
    parts = metadata.split()
    if not separator or len(parts) != 3 or parts[2] != b"0":
        fail("AEI005", f"intended staged path has an invalid index entry: {path_text}")
    try:
        return parts[0].decode("ascii")
    except UnicodeDecodeError:
        fail("AEI005", f"intended staged path has an invalid index mode: {path_text}")


def validate_staged_diff_check(
    repo: Path, whitespace_allowances: dict[str, str], staged_paths: list[str]
) -> None:
    # The ordinary case needs one Git check. With historical allowances, a
    # diagnostic prefix cannot identify a path: ':' is legal in POSIX names.
    # Check each exact literal path separately before suppressing its own
    # approved whitespace diagnostic.
    check_paths: list[str | None] = staged_paths if whitespace_allowances else [None]
    for path in check_paths:
        arguments = ["git", "-C", str(repo), "diff", "--cached", "--check", "--"]
        if path is not None:
            arguments.append(f":(literal){path}")
        result = subprocess.run(
            arguments, check=False, capture_output=True, text=True, encoding="utf-8"
        )
        if result.returncode == 0:
            continue
        lines = result.stdout.splitlines()
        remaining: list[str] = []
        index = 0
        while index < len(lines):
            line = lines[index]
            allowed = (
                path is not None
                and path in whitespace_allowances
                and line.startswith(f"{path}:")
                and line.endswith((": trailing whitespace.", ": new blank line at EOF."))
            )
            if allowed:
                index += 1
                if index < len(lines) and lines[index].startswith("+"):
                    index += 1
                continue
            remaining.append(line)
            index += 1
        if remaining or result.stderr.strip():
            detail = " | ".join(remaining + ([result.stderr.strip()] if result.stderr.strip() else []))
            fail("AEI010", f"staged candidate failed git diff --cached --check: {detail}")


def delivery_command(args: argparse.Namespace) -> str:
    repo = Path(args.repo).resolve()
    if not (repo / ".git").exists() and not run_git(repo, "rev-parse", "--git-dir").strip():
        fail("AEI004", "repository root is not a Git worktree")
    before = git_state(repo)
    candidate_mode = "Staged" if args.staged else "Worktree"
    intended: list[str] = []
    intended_paths: dict[str, Path] = {}
    for value in args.intended:
        normalized, path = relative_path(repo, value)
        if normalized in intended_paths:
            fail("AEI005", f"duplicate intended path: {normalized}")
        if not args.staged and path.is_symlink():
            fail("AEI005", f"intended path must not be a symbolic link: {normalized}")
        if not args.staged and (not path.exists() or not path.is_file()):
            fail("AEI005", f"intended path is not an existing file: {normalized}")
        if args.staged and path.exists() and not path.is_file():
            fail("AEI005", f"intended staged path is not a file: {normalized}")
        ignored = subprocess.run(
            ["git", "-C", str(repo), "check-ignore", "--quiet", "--", normalized],
            check=False,
        ).returncode == 0
        if ignored:
            fail("AEI005", f"intended path is ignored: {normalized}")
        intended.append(normalized)
        intended_paths[normalized] = path

    whitespace_allowances: dict[str, str] = {}
    for value in args.allow_historical_whitespace:
        path_text, separator, expected_hash = value.rpartition("=")
        expected_hash = expected_hash.lower()
        if not separator or not re.fullmatch(r"[0-9a-f]{64}", expected_hash):
            fail(
                "AEI009",
                "historical whitespace allowance must be PATH=64-hex-raw-SHA256",
            )
        normalized, path = relative_path(repo, path_text)
        if normalized in whitespace_allowances:
            fail("AEI009", f"duplicate historical whitespace allowance: {normalized}")
        if normalized not in intended_paths or intended_paths[normalized] != path:
            fail(
                "AEI009",
                f"historical whitespace allowance must name an intended file: {normalized}",
            )
        whitespace_allowances[normalized] = expected_hash

    tracked = git_nul_fields(repo, "diff", "--name-only", "-z", "HEAD", "--")
    untracked = git_nul_fields(repo, "ls-files", "--others", "--exclude-standard", "-z")
    staged_status = staged_name_status(repo) if args.staged else {}
    staged_paths = sorted(staged_status)
    if args.staged:
        if sorted(intended) != staged_paths:
            fail(
                "AEI010",
                "staged path inventory differs from intended paths: "
                f"intended={sorted(intended)}, staged={staged_paths}",
            )
    else:
        for path_text in intended:
            if path_text not in untracked and path_text not in tracked:
                fail("AEI005", f"intended path is neither changed nor untracked: {path_text}")

    for path_text in whitespace_allowances:
        if args.staged:
            if staged_status.get(path_text) != "A":
                fail(
                    "AEI009",
                    "historical whitespace allowance requires a newly added staged file: "
                    + path_text,
                )
        elif path_text not in untracked:
            fail(
                "AEI009",
                "historical whitespace allowance requires an intended untracked file: "
                + path_text,
            )

    checked = staged_paths if args.staged else sorted(set(tracked + intended))
    used_allowances: set[str] = set()
    for path_text in checked:
        if args.staged:
            if staged_status[path_text] == "D":
                continue
            mode = staged_file_mode(repo, path_text)
            if mode not in {"100644", "100755"}:
                fail(
                    "AEI005",
                    f"intended staged path is not a regular file in the index: "
                    f"{path_text} (mode {mode})",
                )
            raw = run_git_bytes(repo, "show", f":{path_text}")
            if validate_text_bytes(
                raw, path_text, whitespace_allowances.get(path_text, ""), staged=True
            ):
                used_allowances.add(path_text)
        else:
            _, path = relative_path(repo, path_text)
            if path.exists() and path.is_file():
                if validate_text_whitespace(
                    path, path_text, whitespace_allowances.get(path_text, "")
                ):
                    used_allowances.add(path_text)
    unused_allowances = sorted(set(whitespace_allowances) - used_allowances)
    if unused_allowances:
        fail(
            "AEI009",
            "historical whitespace allowance was not required: "
            + ", ".join(unused_allowances),
        )

    if args.staged:
        validate_staged_diff_check(repo, whitespace_allowances, staged_paths)

    after = git_state(repo)
    if before != after:
        fail("AEI008", "delivery validation changed index or worktree state")
    unrelated = sorted(set(untracked) - set(intended))
    return json.dumps(
        {
            "schemaVersion": "1.0",
            "result": "Pass",
            "candidateMode": candidate_mode,
            "trackedPaths": sorted(tracked),
            "intendedUntrackedPaths": sorted(set(intended) & set(untracked)),
            "unrelatedUntrackedPaths": unrelated,
            "checkedPaths": checked,
            **({"stagedPaths": staged_paths} if args.staged else {}),
            "historicalWhitespaceAllowances": [
                {"path": path_text, "rawSha256": whitespace_allowances[path_text]}
                for path_text in sorted(whitespace_allowances)
            ],
            "indexTree": before[0],
            "worktreeStatusSha256": before[1],
        },
        indent=2,
    )


def checked_copy(repo, name, data):
    """Publish only a fresh attempt payload or result to the runner-owned area."""
    relative = PurePosixPath(name)
    if (relative.as_posix() != name or len(relative.parts) != 5 or
            relative.parts[:3] != (".specify", "runtime", "autonomous-routing") or
            any(not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9._-]*", part) for part in relative.parts[3:])):
        fail("AEI108", "host writes require a fixed routing path")
    routing_root = repo / ".specify" / "runtime" / "autonomous-routing"
    directory = routing_root / os.path.basename(relative.parts[3])
    if os.path.realpath(directory) != str(directory):
        raise EvidenceError("AEI108", "redirected routing directory")
    target = confined_file(directory, relative.name)
    try:
        prior = file_bytes(target)
    except FileNotFoundError:
        write_atomic(repo, relative, data, create_only=True)
    else:
        if prior != data:
            fail("AEI108", "prior attempt file differs")
    if os.path.realpath(directory) != str(directory) or file_bytes(target) != data:
        fail("AEI108", "published artifact changed")
    return target


def documentation_file(repo: Path, name: str) -> Path:
    relative, path = relative_path(repo, name)
    if (relative != name or ":" in name or ".git" in (part.casefold() for part in PurePosixPath(name).parts)
            or path.resolve(strict=False) != path):
        fail("AEI109", "documentation evidence requires a literal, non-link repository path")
    return path


def documentation_diff(repo: Path, base: str, excluded: set[str]) -> dict:
    """Compare final worktree bytes with Git blobs. Never stage or refresh the index."""
    options = ("--name-only", "-z", "--no-renames", "--no-ext-diff")
    names = set(git_nul_fields(repo, "--no-optional-locks", "diff", *options, base, "--"))
    names.update(git_nul_fields(repo, "ls-files", "-z", "--others", "--exclude-standard"))
    staged = set(git_nul_fields(repo, "--no-optional-locks", "diff", "--cached", *options, "HEAD", "--"))
    if staged.intersection(git_nul_fields(repo, "--no-optional-locks", "diff", *options, "--")) - excluded:
        fail("AEI109", "staged and working copies disagree on a staged path")
    blobs = {}
    for row in git_nul_fields(repo, "ls-tree", "-r", "-z", base):
        metadata, name = row.split("\t", 1)
        if name in names:
            mode, kind, oid = metadata.split()
            if kind != "blob" or mode not in ("100644", "100755"):
                fail("AEI109", "only regular files can enter documentation review")
            blobs[name] = oid
    result = {}
    for name in sorted(names - excluded):
        path = documentation_file(repo, name)
        before = run_git_bytes(repo, "cat-file", "blob", blobs[name]) if name in blobs else None
        after = file_bytes(path) if path.exists() else None
        if before is None and after is None:
            fail("AEI109", "documentation inventory changed during inspection")
        result[name] = before, after
    return result


def check_documentation(state_path, base, inventory=False, links=False, historical=False):
    """The operator supplies the original commit independently of mutable run state."""
    import documentation_impact as impact

    state = impact.load(file_bytes(state_path))
    if (not isinstance(state, dict) or state.get("schemaVersion") != "1.2"
            or not re.fullmatch(r"[a-f0-9]{40}(?:[a-f0-9]{24})?", base)):
        fail("AEI109", "new runs require state 1.2 and a trusted full --base-commit")
    feature = f"specs/{state_path.parent.name}"
    if (state_path.name != "autonomous-run-state.json" or state_path.parent.parent.name != "specs"
            or state.get("featurePath") != feature):
        fail("AEI109", "documentation state must match its exact feature directory")
    repo = state_path.parents[2]
    if Path(run_git(repo, "rev-parse", "--show-toplevel").strip()).resolve() != repo:
        fail("AEI109", "documentation state must be under the project root")
    binding = state.get("documentationImpact")
    if not isinstance(binding, dict) or binding.get("baseCommit") != base:
        fail("AEI109", "missing documentation binding or wrong original commit")
    if run_git(repo, "rev-parse", "--verify", base + "^{commit}").strip() != base:
        fail("AEI109", "starting commit must be a full Git commit ID")
    run_git(repo, "merge-base", "--is-ancestor", base, "HEAD")
    record_path = f"{feature}/documentation-impact.json"
    excluded = {record_path, f"{feature}/{state_path.name}"}

    visible = set(git_nul_fields(repo, "ls-files", "-z", "--cached", "--others", "--exclude-standard"))

    references = set()

    def read(name):
        references.add(name)
        if name not in visible:
            raise ValueError("ignored or missing documentation: " + name)
        if name in excluded:
            raise ValueError("the review cannot cite itself or its checkpoint")
        return file_bytes(documentation_file(repo, name))

    read.directory = lambda folder: any(key.startswith(folder + "/") for key in visible)
    if inventory:
        paths = documentation_diff(repo, base, excluded)
        return json.dumps({"changedPaths": sorted(paths), "changeSetSha256": impact.digest(paths)})
    stage = state.get("stage")
    status = binding.get("status")
    if links and status != "Verified":
        fail("AEI109", "verified documentation required to export references")
    if status == "Verified":
        raw = file_bytes(documentation_file(repo, record_path))
        if hashlib.sha256(raw).hexdigest() != binding.get("sha256"):
            fail("AEI109", "documentation review changed since acceptance")
        record = impact.load(raw)
        if not isinstance(record, dict) or record.get("feature") != state_path.parent.name:
            fail("AEI109", "documentation review belongs to another feature")
        if historical:
            # Only the last cumulative diff can be replayed. A historical export
            # derives paths from the pinned record, never a new approval.
            for entry in record["entries"]:
                for key in ("canonicalSource", "evidence"):
                    read(impact.path(entry[key]))
                if entry["decision"] == "GeneratedUpdate":
                    read(impact.path(entry["generatedSource"]["path"]))
                if entry["decision"] == "FollowUp":
                    import datetime
                    if datetime.date.fromisoformat(entry["dueDate"]) < datetime.datetime.now(datetime.timezone.utc).date():
                        fail("AEI109", "expired follow-up")
                    if entry["criticality"] != "Normal":
                        read(impact.path(entry["acceptedRiskEvidence"]))
                for example in entry.get("exampleChecks", []):
                    folder = example["workingDirectory"]
                    read(impact.path(("" if folder == "." else folder + "/") + example["file"]))
                for name in entry["reviewedDocuments"]:
                    if name not in visible and name in entry["affectedDocuments"]:
                        continue
                    data = read(impact.path(name))
                    if name.lower().endswith((".md", ".markdown")):
                        impact.markdown(name, data, read)
        else:
            impact.validate(record, documentation_diff(repo, base, excluded), read)
        reviewed = {p for e in record["entries"] for p in e["reviewedDocuments"]}
        if not set(binding.get("reviewedDocuments", [])) <= reviewed:
            fail("AEI109", "planned review paths dropped from final decision")
    elif (state.get("status") == "Completed" or stage in ("Publish", "Review", "MergeAndSync", "Retrospective")
          or state.get("closeout", {}).get("finalValidation") == "Completed" or binding.get("sha256") != "N/A"):
        fail("AEI109", "current Verified documentation review required before closeout")
    elif status == "Planned":
        require_text(binding, "planningReview", "documentationImpact")
        reviewed = binding.get("reviewedDocuments")
        if not isinstance(reviewed, list) or not reviewed or not all(isinstance(p, str) for p in reviewed):
            fail("AEI109", "list the reader paths reviewed during planning")
        for name in reviewed:
            read(name)
    elif status != "Pending" or stage not in ("Preflight", "Specify", "Clarify", "Checklists", "Plan"):
        fail("AEI109", "documentation review must be Planned before plan review")
    return json.dumps(sorted(references)) if links else ""


def recheck(state_path, base=""):
    """Read-only replay of runner-owned bindings, preserving older schema 1.1 states."""
    state_path = selected_file(state_path)
    state = load_json(state_path, "run state")
    if base or state.get("schemaVersion") == "1.2" or "documentationImpact" in state:
        check_documentation(state_path, base)
    if state_path.parent.parent.name != "specs":
        fail("AEI108", "run state must be feature-local")
    for item in (state.get("routing") or {}).get("phases", []):
        if item.get("status") != "Completed" or not {"resultRawSha256", "payloadRawSha256"}.intersection(item):
            continue
        repo = state_path.parents[2]
        phase = require_text(item, "phaseId", "phase")
        attempt = require_text(item, "attemptId", "phase")
        run = require_text(state, "runId", "state")
        expected = f".specify/runtime/autonomous-routing/{run}/{phase}.{attempt}.result.json"
        if item.get("resultPath") != expected:
            fail("AEI108", "unexpected archived result path")
        _, path = relative_path(repo, expected)
        if path.resolve() != path or hashlib.sha256(file_bytes(path)).hexdigest() != item.get("resultRawSha256"):
            fail("AEI108", "archived result changed")
        result = load_json(path, "archived result")
        payload = require_text(item, "expectedPayloadPath", "phase")
        payload = payload.replace("{runId}", run).replace("{phaseId}", phase).replace("{attemptId}", attempt)
        _, artifact = relative_path(repo, payload)
        if (result.get("phaseId") != phase or result.get("attemptId") != attempt or
                result.get("outcome") != "Completed" or result.get("payloadPath") != payload or
                normalized_hash(path) != item.get("resultSha256") or
                normalized_hash(artifact) != result.get("payloadSha256") or
                hashlib.sha256(file_bytes(artifact)).hexdigest() != item.get("payloadRawSha256")):
            fail("AEI108", "archived attempt or payload differs")
    return ""


def check_cases(wanted, actual):
    """The trusted test contract owns the complete inventory, not its producer."""
    def ids(values):
        return (isinstance(values, list) and all(isinstance(v, str) and v and v == v.strip() for v in values)
                and len(values) == len(set(values)))
    if not ids(wanted) or not wanted:
        fail("AEI201", "required tests need unique nonempty expectedCaseIds")
    if not isinstance(actual, dict) or actual.get("started") is not True:
        fail("AEI202", "test process did not start")
    if type(actual.get("exitCode")) is not int or actual["exitCode"] != 0:
        fail("AEI202", "test process exit code is missing or nonzero")
    ran = actual.get("executedCaseIds")
    if not ids(ran) or not ran or set(ran) != set(wanted):
        fail("AEI202", "executed case IDs must match the unique expected inventory")
    for field in ("skippedCaseIds", "failedCaseIds"):
        if actual.get(field) != []:
            fail("AEI202", f"required test evidence needs an empty {field} array")


def handoff_command(args):
    """Compare a separately supplied decision, never grant or write approval."""
    decision = load_json(Path(args.decision), "operator decision")
    current = {"runId": args.run_id, "scope": args.scope, "featurePath": args.feature_path,
               "reportSha256": hashlib.sha256(file_bytes(Path(args.report))).hexdigest(),
               "productSha256": hashlib.sha256(file_bytes(Path(args.product))).hexdigest()}
    if (any(not value.strip() for value in current.values()) or decision.get("decision") != "Accepted" or
            any(decision.get(k) != v for k, v in current.items())):
        fail("AEI109", "review the current product and report with the designated person", 3)
    return json.dumps({"result": "DecisionMatches", **current})


def host_payload(args):
    raw = file_bytes(Path(args.result))
    result = load_json(Path(args.result), "read-only phase result")
    name = args.expected_payload
    if (not args.attempt_id or not PurePosixPath(name).name.startswith(f"{args.phase_id}.{args.attempt_id}.")
            or name.endswith(".result.json") or name.endswith(".log.txt")):
        fail("AEI108", "inline payload must be attempt-specific")
    validate_phase_fields(args, result, capture=True)
    require_text(result, "payloadText", "read-only phase result")
    data = result["payloadText"].encode("utf-8")
    if (result.get("payloadPath") != name or b"\x00" in data or
            result.get("payloadSha256") != hashlib.sha256(normalize(data)).hexdigest() or
            raw != file_bytes(Path(args.result))):
        fail("AEI108", "inline payload differs from its accepted path or digest")
    path = checked_copy(Path(os.path.realpath(args.repo)), name, data)
    return json.dumps({"payloadSha256": normalized_hash(path), "rawSha256": hashlib.sha256(file_bytes(path)).hexdigest()})


def validate_phase_fields(args, result, capture=False):
    if args.exit_code != 0:
        fail("AEI101", f"phase process exited {args.exit_code}", 3)
    if result.get("schemaVersion") != "1.0":
        fail("AEI102", "phase result schemaVersion must be 1.0", 3)
    if require_text(result, "phaseId", "phase result") != args.phase_id:
        fail("AEI103", "phase result does not match the requested phase", 3)
    attempt_id = require_text(result, "attemptId", "phase result")
    if args.attempt_id and attempt_id != args.attempt_id:
        fail("AEI103", "phase result attemptId does not match the active attempt", 3)
    outcome = require_text(result, "outcome", "phase result")
    if outcome == "Blocked":
        require_text(result, "blockedReason", "phase result")
        fail("AEI104", "phase result is Blocked", 3)
    if outcome != "Completed":
        fail("AEI104", f"phase outcome is not Completed: {outcome}", 3)
    expected = result.get("expectedTasks")
    completed = result.get("completedTasks")
    if not isinstance(expected, int) or isinstance(expected, bool) or expected < 1:
        fail("AEI105", "expectedTasks must be a positive integer", 3)
    if expected != args.expected_tasks or args.expected_tasks < 1:
        fail("AEI105", "expectedTasks differs from the accepted phase contract", 3)
    if not isinstance(completed, int) or isinstance(completed, bool) or completed != expected:
        fail("AEI105", "completedTasks must equal expectedTasks", 3)
    if result.get("gatesSatisfied") is not True or (not capture and args.gate_exit_code != 0):
        fail("AEI106", "independent phase gate did not pass", 3)
    return expected


def phase_command(args: argparse.Namespace) -> str:
    result_path = selected_file(args.result)
    raw = file_bytes(result_path)
    result = load_json(result_path, "phase result")
    expected = validate_phase_fields(args, result)
    payload_text = require_text(result, "payloadPath", "phase result")
    payload_hash = require_text(result, "payloadSha256", "phase result").lower()
    repo = Path(os.path.realpath(args.repo))
    payload_name, payload_path = relative_path(repo, payload_text)
    expected_name, _ = relative_path(repo, args.expected_payload)
    if payload_name != expected_name:
        fail("AEI107", "phase payload differs from the accepted artifact", 3)
    if not payload_path.is_file():
        fail("AEI107", f"phase payload is missing: {payload_text}", 3)
    payload_raw = file_bytes(payload_path)
    if getattr(args, "inline_payload", False) and (
            not isinstance(result.get("payloadText"), str) or result["payloadText"].encode() != payload_raw):
        fail("AEI107", "inline payload bytes changed", 3)
    if hashlib.sha256(normalize(payload_raw)).hexdigest() != payload_hash:
        fail("AEI107", "phase payload hash does not match", 3)
    if args.task_manifest:
        _, task_path = relative_path(repo, args.task_manifest)
        if not task_path.is_file():
            fail("AEI105", "accepted task manifest is missing", 3)
        task_lines, inventory_hash = task_inventory(task_path)
        if (len(task_lines) != expected or any(mark == " " for mark, _ in task_lines)
                or inventory_hash != args.task_inventory_sha):
            fail("AEI105", "task manifest does not prove all expected tasks complete", 3)
    if file_bytes(result_path) != raw:
        fail("AEI108", "source result changed")
    if getattr(args, "publish_result", ""):
        name = args.publish_result
        if not args.attempt_id or PurePosixPath(name).name != f"{args.phase_id}.{args.attempt_id}.result.json":
            fail("AEI108", "result publication must be attempt-specific")
        result_path = checked_copy(repo, name, raw)
    final = file_bytes(result_path)
    if raw != final or payload_raw != file_bytes(payload_path):
        fail("AEI108", "result or payload changed during validation")
    return json.dumps(
        {
            "schemaVersion": "1.0",
            "result": "Completed",
            "rawSha256": hashlib.sha256(final).hexdigest(),
            "payloadRawSha256": hashlib.sha256(payload_raw).hexdigest(),
            "phaseId": args.phase_id,
            "normalizedSha256": hashlib.sha256(normalize(final)).hexdigest(),
            "payloadSha256": payload_hash,
        },
        indent=2,
    )


def task_inventory(path: Path) -> tuple[list[tuple[str, str]], str]:
    lines = re.findall(
        r"(?m)^\s*-\s*\[([ xX])\]\s+(.+?)\s*$",
        normalized_bytes(path).decode("utf-8"),
    )
    inventory = "\n".join(text.strip() for _, text in lines).encode("utf-8")
    return lines, hashlib.sha256(inventory).hexdigest()


def task_contract_command(args: argparse.Namespace) -> str:
    repo = Path(args.repo).resolve()
    _, path = relative_path(repo, args.task_manifest)
    if not path.is_file():
        fail("AEI105", "accepted task manifest is missing", 3)
    lines, inventory_hash = task_inventory(path)
    if len(lines) != args.expected_tasks or args.expected_tasks < 1:
        fail("AEI105", "accepted task count differs from the task manifest", 3)
    if normalized_hash(path) != args.accepted_hash:
        fail("AEI105", "task manifest differs from the accepted state hash", 3)
    return json.dumps({"taskInventorySha256": inventory_hash}, indent=2)


def write_state_command(args: argparse.Namespace) -> str:
    """Write through a pinned parent, so a worker cannot swap its pathname."""
    repo = Path(args.repo_root)
    raw_parts = args.relative_state.split("/")
    relative = PurePosixPath(args.relative_state)
    if (not repo.is_absolute() or relative.is_absolute() or len(relative.parts) < 3
            or relative.parts[0] != "specs" or "\\" in args.relative_state
            or any(part in ("", ".", "..") or ":" in part for part in raw_parts)):
        fail("AEI601", "State must be feature-local under the trusted repository")
    data = sys.stdin.buffer.read()
    try:
        parsed = json.loads(data.decode("utf-8-sig", errors="strict"))
    except (UnicodeError, json.JSONDecodeError) as exc:
        fail("AEI601", f"State write input is not UTF-8 JSON: {exc}")
    if not isinstance(parsed, dict):
        fail("AEI601", "State write input must be one JSON object")
    return write_atomic(repo, relative, data)


def write_atomic(repo, relative, data, create_only=False):
    basename = relative.parts[-1]
    parent_parts = relative.parts[:-1]
    temporary = f".{basename}.tmp.{uuid.uuid4().hex}"
    if os.name == "posix":
        flags = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW
        directory = os.open(repo, flags)
        try:
            for part in parent_parts:
                next_directory = os.open(part, flags, dir_fd=directory)
                os.close(directory)
                directory = next_directory
            if not create_only and not stat.S_ISREG(os.stat(basename, dir_fd=directory, follow_symlinks=False).st_mode):
                fail("AEI601", "State target is not an existing regular file")
            created = False
            try:
                stream = os.open(
                    temporary, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW,
                    0o600, dir_fd=directory,
                )
                created = True
                with os.fdopen(stream, "wb") as output:
                    output.write(data)
                    output.flush()
                    os.fsync(output.fileno())
                if create_only:
                    os.link(temporary, basename, src_dir_fd=directory, dst_dir_fd=directory, follow_symlinks=False)
                    os.unlink(temporary, dir_fd=directory)
                else:
                    os.replace(temporary, basename, src_dir_fd=directory, dst_dir_fd=directory)
                created = False
                try:
                    os.fsync(directory)
                except OSError as exc:
                    # Some mounted filesystems do not support directory fsync.
                    if exc.errno not in (errno.EINVAL, errno.ENOTSUP, errno.EOPNOTSUPP):
                        raise
            finally:
                if created:
                    os.unlink(temporary, dir_fd=directory)
        finally:
            os.close(directory)
    else:
        # Keep every Windows ancestor open without FILE_SHARE_DELETE while the
        # pathname-based replace runs; reject junctions and other reparse points.
        import ctypes
        from ctypes import wintypes

        kernel = ctypes.WinDLL("kernel32", use_last_error=True)
        kernel.CreateFileW.argtypes = (
            wintypes.LPCWSTR, wintypes.DWORD, wintypes.DWORD, wintypes.LPVOID,
            wintypes.DWORD, wintypes.DWORD, wintypes.HANDLE,
        )
        kernel.CreateFileW.restype = wintypes.HANDLE
        kernel.GetFileAttributesW.argtypes = (wintypes.LPCWSTR,)
        kernel.GetFileAttributesW.restype = wintypes.DWORD
        kernel.CloseHandle.argtypes = (wintypes.HANDLE,)
        handles = []
        parent = repo
        try:
            for directory_path in (repo, *(repo.joinpath(*parent_parts[:i]) for i in range(1, len(parent_parts) + 1))):
                handle = kernel.CreateFileW(str(directory_path), 0, 3, None, 3, 0x02200000, None)
                if handle == wintypes.HANDLE(-1).value:
                    raise OSError(ctypes.get_last_error(), f"Cannot pin State directory: {directory_path}")
                handles.append(handle)
                if kernel.GetFileAttributesW(str(directory_path)) & 0x400:
                    fail("AEI601", "State directory is a reparse point")
                parent = directory_path
            directory = os.path.realpath(parent)
            target_path = os.path.realpath(confined_file(parent, basename))
            temporary_path = os.path.realpath(confined_file(parent, temporary))
            if not target_path.startswith(directory + os.sep):
                raise EvidenceError("AEI601", "State target outside pinned parent")
            if not temporary_path.startswith(directory + os.sep):
                raise EvidenceError("AEI601", "Temporary file outside pinned parent")
            if not create_only and kernel.GetFileAttributesW(target_path) & 0x410:
                fail("AEI601", "State target is missing, a directory or a reparse point")
            try:
                with open(temporary_path, "xb") as output:
                    output.write(data)
                    output.flush()
                    os.fsync(output.fileno())
                # On Windows rename fails if the destination already exists.
                (os.rename if create_only else os.replace)(temporary_path, target_path)
            finally:
                Path(temporary_path).unlink(missing_ok=True)
        finally:
            for handle in reversed(handles):
                kernel.CloseHandle(handle)
    return ""


def validate_requirements(path: Path) -> tuple[dict, str]:
    data = load_json(path, "requirements")
    if data.get("schemaVersion") != "1.0":
        fail("AEI201", "requirements schemaVersion must be 1.0")
    gates = data.get("gates")
    if not isinstance(gates, list) or not gates:
        fail("AEI201", "requirements gates must be a non-empty array")
    by_id: dict[str, dict] = {}
    for gate in gates:
        if not isinstance(gate, dict):
            fail("AEI201", "each requirements gate must be an object")
        gate_id = require_text(gate, "gateId", "requirements gate")
        if gate_id in by_id:
            fail("AEI201", f"duplicate gateId: {gate_id}")
        applicability = require_text(gate, "applicability", gate_id)
        if applicability not in ("Applicable", "N/A"):
            fail("AEI201", f"invalid applicability for {gate_id}")
        if applicability == "Applicable":
            commands = gate.get("requiredCommandTokens")
            runners = gate.get("requiredRunnerOrPlatformTokens")
            if (not isinstance(commands, list) or not commands or
                    any(not isinstance(token, str) or not token.strip() for token in commands)):
                fail("AEI201", f"Applicable gate needs nonempty requiredCommandTokens: {gate_id}")
            if (not isinstance(runners, list) or
                    any(not isinstance(token, str) or not token.strip() for token in runners)):
                fail("AEI201", f"requiredRunnerOrPlatformTokens must be a string array: {gate_id}")
        by_id[gate_id] = gate
    return by_id, normalized_hash(path)


def validate_gate_entries(evidence: dict, requirements: dict, expected_head: str) -> None:
    entries = evidence.get("entries")
    if not isinstance(entries, list) or not entries:
        fail("AEI202", "evidence entries must be a non-empty array")
    grouped: dict[str, list[dict]] = {}
    for entry in entries:
        if not isinstance(entry, dict):
            fail("AEI202", "each evidence entry must be an object")
        gate_id = require_text(entry, "gateId", "evidence entry")
        if gate_id not in requirements:
            fail("AEI202", f"undeclared gateId: {gate_id}")
        grouped.setdefault(gate_id, []).append(entry)
        requirement = requirements[gate_id]
        if entry.get("applicability") != requirement.get("applicability"):
            fail("AEI202", f"applicability mismatch: {gate_id}")
        if entry.get("requiredScope") != requirement.get("requiredScope"):
            fail("AEI202", f"scope mismatch: {gate_id}")
        if str(entry.get("headSha", "")).lower() != expected_head.lower():
            fail("AEI202", f"head mismatch: {gate_id}")
        if requirement.get("applicability") == "Applicable":
            for field in ("provider", "runId", "workflow", "job", "runnerOrPlatform", "executedCommand", "evidenceReference"):
                require_text(entry, field, gate_id)
            if "expectedCaseIds" in requirement or "caseExecution" in entry:
                check_cases(requirement.get("expectedCaseIds"), entry.get("caseExecution"))
            if entry.get("result") != "Pass":
                fail("AEI202", f"Applicable gate is not Pass: {gate_id}")
            for token in requirement.get("requiredCommandTokens", []):
                if token not in str(entry.get("executedCommand", "")):
                    fail("AEI202", f"missing command token for {gate_id}: {token}")
            for token in requirement.get("requiredRunnerOrPlatformTokens", []):
                if token not in str(entry.get("runnerOrPlatform", "")):
                    fail("AEI202", f"missing runner token for {gate_id}: {token}")
        else:
            if entry.get("result") != "N/A":
                fail("AEI202", f"N/A gate result must be N/A: {gate_id}")
            require_text(entry, "rationale", gate_id)
            require_text(entry, "reevaluationTrigger", gate_id)
    if set(grouped) != set(requirements):
        fail("AEI202", "evidence must cover every declared gate exactly")
    for gate_id, rows in grouped.items():
        primary = [row for row in rows if row.get("evidenceRole") == "Primary"]
        if len(primary) != 1:
            fail("AEI202", f"gate needs exactly one Primary row: {gate_id}")


def historical_gate(evidence: dict, requirements: dict, requirements_hashes: set[str], head: str) -> str:
    if evidence.get("schemaVersion") != "1.0":
        fail("AEI203", "historical evidence schemaVersion must be 1.0")
    if str(evidence.get("requirementsSha256", "")).lower() not in requirements_hashes:
        fail("AEI203", "historical requirementsSha256 mismatch")
    if str(evidence.get("reviewedHead", "")).lower() != head.lower():
        fail("AEI203", "historical evidence reviewedHead mismatch")
    validate_gate_entries(evidence, requirements, head)
    return json.dumps({"schemaVersion": "1.0", "result": "HistoricalOnly", "mergeAuthorized": False}, indent=2)


def gate_command(args: argparse.Namespace) -> str:
    if not re.fullmatch(r"(?:[0-9a-fA-F]{40}|[0-9a-fA-F]{64})", args.head):
        fail("AEI201", "head must be a full 40- or 64-character Git object ID")
    requirements_path = Path(args.requirements)
    evidence_path = Path(args.evidence)
    requirements, requirements_hash = validate_requirements(requirements_path)
    evidence = load_json(evidence_path, "gate evidence")
    if args.historical:
        raw_requirements_hash = hashlib.sha256(requirements_path.read_bytes()).hexdigest()
        return historical_gate(
            evidence,
            requirements,
            {requirements_hash, raw_requirements_hash},
            args.head,
        )
    if evidence.get("schemaVersion") != "2.0":
        fail("AEI203", "new delivery requires Gate Evidence schemaVersion 2.0")
    snapshot_type = require_text(evidence, "snapshotType", "gate evidence")
    if snapshot_type not in ("PreMerge", "PostMerge"):
        fail("AEI203", "snapshotType must be PreMerge or PostMerge")
    require_text(evidence, "snapshotId", "gate evidence")
    captured = require_text(evidence, "capturedAt", "gate evidence")
    if not captured.endswith("Z"):
        fail("AEI203", "capturedAt must be UTC")
    if str(evidence.get("requirementsSha256", "")).lower() != requirements_hash:
        fail("AEI203", "requirementsSha256 does not match normalized requirements")
    if str(evidence.get("reviewedHead", "")).lower() != args.head.lower():
        fail("AEI203", "reviewedHead does not match --head")
    validate_gate_entries(evidence, requirements, args.head)
    merge_commit = str(evidence.get("mergeCommit", "")).strip()
    pre_hash = str(evidence.get("acceptedPreMergeSha256", "")).strip().lower()
    changed_paths = evidence.get("changedPaths", [])
    if snapshot_type == "PreMerge":
        if merge_commit or pre_hash:
            fail("AEI204", "PreMerge evidence cannot claim merge facts")
    else:
        if not re.fullmatch(r"(?:[0-9a-fA-F]{40}|[0-9a-fA-F]{64})", args.merge_commit):
            fail("AEI205", "PostMerge requires an independently supplied expected merge commit")
        if not re.fullmatch(r"(?:[0-9a-fA-F]{40}|[0-9a-fA-F]{64})", merge_commit):
            fail("AEI205", "PostMerge mergeCommit must be a full Git object ID")
        if merge_commit.lower() != args.merge_commit.lower():
            fail("AEI205", "PostMerge mergeCommit does not match expected merge")
        if not isinstance(changed_paths, list) or changed_paths:
            fail("AEI205", "PostMerge changedPaths must be empty")
        pre_path_text = require_text(evidence, "acceptedPreMergePath", "gate evidence")
        pre_path = Path(pre_path_text)
        if not pre_path.is_file():
            fail("AEI205", "accepted PreMerge evidence is missing")
        if normalized_hash(pre_path) != pre_hash:
            fail("AEI205", "accepted PreMerge hash mismatch")
        pre = load_json(pre_path, "accepted PreMerge evidence")
        if pre.get("schemaVersion") != "2.0" or pre.get("snapshotType") != "PreMerge":
            fail("AEI205", "accepted evidence is not a schema-2.0 PreMerge snapshot")
        if str(pre.get("reviewedHead", "")).lower() != args.head.lower():
            fail("AEI205", "accepted PreMerge reviewedHead mismatch")
        if str(pre.get("requirementsSha256", "")).lower() != requirements_hash:
            fail("AEI205", "accepted PreMerge requirements mismatch")
        if pre.get("mergeCommit") or pre.get("acceptedPreMergeSha256"):
            fail("AEI205", "accepted PreMerge snapshot contains merge facts")
        validate_gate_entries(pre, requirements, args.head)
    return json.dumps(
        {
            "schemaVersion": "2.0",
            "result": "Pass",
            "snapshotType": snapshot_type,
            "normalizedSha256": normalized_hash(evidence_path),
            "mergeAuthorized": snapshot_type == "PostMerge",
        },
        indent=2,
    )


def parser() -> argparse.ArgumentParser:
    root = argparse.ArgumentParser()
    commands = root.add_subparsers(dest="command", required=True)
    delivery = commands.add_parser("delivery")
    delivery.add_argument("--repo", required=True)
    delivery.add_argument("--intended", action="append", default=[])
    delivery.add_argument("--allow-historical-whitespace", action="append", default=[])
    delivery.add_argument("--staged", action="store_true")
    phase = commands.add_parser("phase")
    phase.add_argument("--repo", required=True)
    phase.add_argument("--result", required=True)
    phase.add_argument("--phase-id", required=True)
    phase.add_argument("--attempt-id", default="")
    phase.add_argument("--exit-code", required=True, type=int)
    phase.add_argument("--expected-tasks", required=True, type=int)
    phase.add_argument("--expected-payload", required=True)
    phase.add_argument("--gate-exit-code", type=int)
    phase.add_argument("--task-manifest", default="")
    phase.add_argument("--task-inventory-sha", default="")
    phase.add_argument("--publish-result", default="")
    phase.add_argument("--inline-payload", action="store_true")
    for name in ("recheck", "documentation-diff", "documentation-links"):
        sub = commands.add_parser(name)
        sub.add_argument("--state", required=True)
        sub.add_argument("--base-commit", default="", required=name != "recheck")
        if name == "documentation-links":
            sub.add_argument("--historical", action="store_true")
    handoff = commands.add_parser("handoff")
    for field in ("run-id", "scope", "feature-path", "report", "product", "decision"):
        handoff.add_argument("--" + field, required=True)
    task_contract = commands.add_parser("task-contract")
    task_contract.add_argument("--repo", required=True)
    task_contract.add_argument("--task-manifest", required=True)
    task_contract.add_argument("--expected-tasks", required=True, type=int)
    task_contract.add_argument("--accepted-hash", required=True)
    state_write = commands.add_parser("state-write")
    state_write.add_argument("--repo-root", required=True)
    state_write.add_argument("--relative-state", required=True)
    gate = commands.add_parser("gate")
    gate.add_argument("--requirements", required=True)
    gate.add_argument("--evidence", required=True)
    gate.add_argument("--head", required=True)
    gate.add_argument("--merge-commit", default="")
    gate.add_argument("--historical", action="store_true")
    return root


def main() -> int:
    args = parser().parse_args()
    try:
        if args.command == "delivery":
            output = delivery_command(args)
        elif args.command == "phase":
            output = host_payload(args) if args.inline_payload and not args.publish_result else phase_command(args)
        elif args.command == "recheck":
            output = recheck(Path(args.state), args.base_commit)
        elif args.command == "documentation-links":
            output = check_documentation(selected_file(args.state), args.base_commit, links=True, historical=args.historical)
        elif args.command == "documentation-diff":
            output = check_documentation(selected_file(args.state), args.base_commit, inventory=True)
        elif args.command == "handoff":
            output = handoff_command(args)
        elif args.command == "task-contract":
            output = task_contract_command(args)
        elif args.command == "state-write":
            output = write_state_command(args)
        else:
            output = gate_command(args)
        if output:
            print(output)
        return 0
    except EvidenceError as exc:
        print(f"ERROR {exc.code}: {exc}", file=sys.stderr)
        return exc.exit_code
    except (OSError, UnicodeError) as exc:
        print(f"ERROR AEI001: {exc}", file=sys.stderr)
        return 2
    except ValueError as exc:
        print(f"ERROR AEI109: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
