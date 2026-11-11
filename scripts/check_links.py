#!/usr/bin/env python3
"""Check every Markdown link in this repository, including links into sibling repositories.

A relative link must resolve here, and a `#fragment` on a Markdown target must name a
heading there. A link of the form `https://github.com/verifiably/<repo>/blob/main/<path>`
(or `/tree/main/`) is checked the same way against the sibling checkout `../<repo>` beside
the main checkout (resolved through Git worktree metadata when run in a linked worktree),
because this repository exists to point into the others and those pointers are what rot.
A sibling that is not checked out on this machine is reported and skipped, never passed.
Files under any directory named `templates` are skipped, at any depth, like `tasks`: a
template's relative links resolve in the repository that copies it, not here.

Exit status: 0 when every checked link resolves, 1 otherwise.
"""

from __future__ import annotations

import os
import re
import subprocess
import sys
from pathlib import Path, PurePosixPath
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r"(?<!!)\[[^]]*]\(([^)\s]+)(?:\s[^)]*)?\)")
HEADING = re.compile(r"^#{1,6}\s+(.*?)\s*$", re.MULTILINE)
FENCE = re.compile(r"^```.*?^```", re.MULTILINE | re.DOTALL)
GITHUB = re.compile(r"\Ahttps://github\.com/verifiably/([\w.-]+)/(?:blob|tree)/main/(.+)\Z")
SKIP_DIRS = {".git", "tasks", ".worktrees", ".tt", "templates"}
LOCAL_GIT_VARS = {
    "GIT_ALTERNATE_OBJECT_DIRECTORIES",
    "GIT_COMMON_DIR",
    "GIT_CONFIG",
    "GIT_CONFIG_COUNT",
    "GIT_CONFIG_PARAMETERS",
    "GIT_DIR",
    "GIT_GRAFT_FILE",
    "GIT_IMPLICIT_WORK_TREE",
    "GIT_INDEX_FILE",
    "GIT_INTERNAL_SUPER_PREFIX",
    "GIT_NAMESPACE",
    "GIT_NO_REPLACE_OBJECTS",
    "GIT_OBJECT_DIRECTORY",
    "GIT_PREFIX",
    "GIT_REPLACE_REF_BASE",
    "GIT_SHALLOW_FILE",
    "GIT_WORK_TREE",
}


def git_env(root: Path) -> dict[str, str]:
    """Environment for querying `root`'s own Git metadata without inherited hook routing."""
    env = {
        k: v
        for k, v in os.environ.items()
        if k not in LOCAL_GIT_VARS and not k.startswith(("GIT_CONFIG_KEY_", "GIT_CONFIG_VALUE_"))
    }
    env["GIT_CEILING_DIRECTORIES"] = str(root.resolve().parent)
    return env


def main_checkout(root: Path) -> Path:
    """Locate the main worktree for `root` from Git worktree metadata."""
    dot_git = root / ".git"
    if not dot_git.exists():
        raise RuntimeError(f"{root} has no .git metadata")
    try:
        proc = subprocess.run(
            ["git", "-C", str(root), "worktree", "list", "--porcelain", "-z"],
            env=git_env(root),
            capture_output=True,
            text=True,
        )
    except OSError as exc:
        raise RuntimeError(f"failed to run git: {exc}") from exc
    if proc.returncode != 0:
        detail = proc.stderr.strip() or f"git exited {proc.returncode}"
        raise RuntimeError(f"cannot read git worktree metadata for {root}: {detail}")
    stanza: list[str] = []
    for entry in proc.stdout.split("\0"):
        if not entry:
            break
        stanza.append(entry)
    if not stanza or not stanza[0].startswith("worktree "):
        raise RuntimeError(f"unexpected git worktree output for {root}")
    if "bare" in stanza[1:]:
        raise RuntimeError(f"{root} belongs to a bare repository with no main checkout")
    checkout = Path(stanza[0].removeprefix("worktree ")).resolve()
    if not checkout.is_dir():
        raise RuntimeError(f"main checkout does not exist: {checkout}")
    return checkout


def heading_slugs(text: str) -> set[str]:
    """The anchors GitHub mints: lowercase, drop punctuation, each space a hyphen."""
    slugs = set()
    for heading in HEADING.findall(FENCE.sub("", text)):
        stripped = re.sub(r"[`*_]", "", heading).lower()
        slugs.add(re.sub(r"[^\w\s-]", "", stripped).replace(" ", "-"))
    return slugs


def check_target(source: Path, target: Path, fragment: str, label: str) -> str | None:
    if not target.exists():
        return f"{source.relative_to(ROOT)}: missing target: {label}"
    if fragment and target.suffix == ".md":
        if unquote(fragment) not in heading_slugs(target.read_text(encoding="utf-8")):
            return f"{source.relative_to(ROOT)}: target resolves but its anchor does not: {label}"
    return None


def markdown_files() -> list[Path]:
    return sorted(
        p for p in ROOT.rglob("*.md") if not SKIP_DIRS.intersection(p.relative_to(ROOT).parts)
    )


def main() -> int:
    try:
        siblings = main_checkout(ROOT).parent
    except RuntimeError as exc:
        print(f"check_links.py: {exc}", file=sys.stderr)
        return 1

    errors: list[str] = []
    skipped: set[str] = set()
    for path in markdown_files():
        body = FENCE.sub("", path.read_text(encoding="utf-8"))
        for raw in LINK.findall(body):
            parts = urlsplit(raw)
            if github := GITHUB.match(raw.split("#", 1)[0]):
                repo, rel = github.groups()
                rel_text = unquote(rel)
                trimmed = rel_text.removesuffix("/")
                rel_parts = trimmed.split("/") if trimmed else []
                if repo in {".", ".."}:
                    errors.append(f"{path.relative_to(ROOT)}: invalid repository in link: {raw}")
                    continue
                if (
                    not rel_parts
                    or rel_text.startswith("/")
                    or "\\" in rel_text
                    or any(part in {"", ".", ".."} for part in rel_parts)
                ):
                    errors.append(f"{path.relative_to(ROOT)}: invalid path in link: {raw}")
                    continue
                sibling = siblings / repo
                if not sibling.is_dir():
                    skipped.add(repo)
                    continue
                sibling_root = sibling.resolve()
                target = (sibling_root / PurePosixPath(*rel_parts)).resolve()
                if not target.is_relative_to(sibling_root):
                    errors.append(
                        f"{path.relative_to(ROOT)}: target escapes sibling repository: {raw}"
                    )
                    continue
                error = check_target(path, target, parts.fragment, raw)
            elif parts.scheme or parts.netloc:
                continue
            elif parts.path.startswith("/"):
                error = f"{path.relative_to(ROOT)}: absolute link is not allowed: {raw}"
            else:
                raw_target = path if not parts.path else path.parent / unquote(parts.path)
                target = raw_target.resolve()
                if not target.is_relative_to(ROOT):
                    error = f"{path.relative_to(ROOT)}: target escapes repository: {raw}"
                else:
                    error = check_target(path, target, parts.fragment, raw)
            if error:
                errors.append(error)
    for repo in sorted(skipped):
        print(f"skipped: ../{repo} is not checked out here; its links were not verified", file=sys.stderr)
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
