from __future__ import annotations

import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

CHECKER_SOURCE = Path(__file__).resolve().parents[1] / "scripts" / "check_links.py"


def build_env(home: Path, extra: dict[str, str] | None = None) -> dict[str, str]:
    """Construct a subprocess environment key by key with full Git isolation."""
    env = {
        "PATH": os.environ["PATH"],
        "HOME": str(home),
        "XDG_CONFIG_HOME": str(home / ".config"),
        "GIT_CONFIG_GLOBAL": "/dev/null",
        "GIT_CONFIG_NOSYSTEM": "1",
        "GIT_AUTHOR_NAME": "Test Author",
        "GIT_AUTHOR_EMAIL": "test@example.com",
        "GIT_COMMITTER_NAME": "Test Author",
        "GIT_COMMITTER_EMAIL": "test@example.com",
        "LANG": "C.UTF-8",
        "PYTHONDONTWRITEBYTECODE": "1",
    }
    if extra:
        env.update(extra)
    return env


class CheckLinksWorktreeTests(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.tmp = Path(self._tmp.name).resolve()
        self.home = self.tmp / "home"
        self.home.mkdir()
        (self.home / ".config").mkdir()
        self.env = build_env(self.home)

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def run_git(self, cwd: Path, *args: str) -> str:
        proc = subprocess.run(
            ["git", "-C", str(cwd), *args],
            env=self.env,
            capture_output=True,
            text=True,
            check=True,
        )
        return proc.stdout.strip()

    def init_repo(self, path: Path) -> Path:
        path.mkdir(parents=True, exist_ok=True)
        self.run_git(path, "init", "-b", "main")
        toplevel = Path(self.run_git(path, "rev-parse", "--show-toplevel")).resolve()
        git_dir = Path(self.run_git(path, "rev-parse", "--absolute-git-dir")).resolve()
        self.assertEqual(toplevel, path.resolve())
        self.assertTrue(git_dir.is_relative_to(path.resolve()))
        return path

    def install_checker(self, repo: Path) -> None:
        dest = repo / "scripts" / "check_links.py"
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(CHECKER_SOURCE, dest)

    def run_checker(
        self, checkout: Path, extra_env: dict[str, str] | None = None
    ) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, "-B", str(checkout / "scripts" / "check_links.py")],
            cwd=str(checkout),
            env=build_env(self.home, extra_env),
            capture_output=True,
            text=True,
        )

    def test_linked_worktree_fails_on_broken_sibling_target_and_anchor(self) -> None:
        ws = self.tmp / "ws"
        atoms = ws / "atoms"
        atoms.mkdir(parents=True)
        (atoms / "README.md").write_text("# atoms\n\n## Install\n", encoding="utf-8")

        main_repo = self.init_repo(ws / "verifiably-docs")
        self.install_checker(main_repo)
        (main_repo / "README.md").write_text(
            "# docs\n\nSee [atoms](https://github.com/verifiably/atoms/blob/main/README.md#install).\n",
            encoding="utf-8",
        )
        self.run_git(main_repo, "add", ".")
        self.run_git(main_repo, "commit", "-m", "chore: initial")

        wt = self.tmp / "storage" / "worktrees" / "wt-broken"
        self.run_git(main_repo, "worktree", "add", str(wt), "-b", "feat/broken")

        (wt / "README.md").write_text(
            "# docs\n\n"
            "- [missing](https://github.com/verifiably/atoms/blob/main/missing.md)\n"
            "- [bad anchor](https://github.com/verifiably/atoms/blob/main/README.md#nonexistent)\n",
            encoding="utf-8",
        )

        wt_res = self.run_checker(wt)
        self.assertEqual(wt_res.returncode, 1, msg=wt_res.stderr)
        self.assertNotIn("skipped:", wt_res.stderr)
        self.assertIn(
            "README.md: missing target: https://github.com/verifiably/atoms/blob/main/missing.md",
            wt_res.stderr,
        )
        self.assertIn(
            "README.md: target resolves but its anchor does not: "
            "https://github.com/verifiably/atoms/blob/main/README.md#nonexistent",
            wt_res.stderr,
        )

        main_res = self.run_checker(main_repo)
        self.assertEqual(main_res.returncode, 0, msg=main_res.stderr)
        self.assertEqual(main_res.stderr, "")

    def test_main_and_linked_worktree_fail_when_broken_and_pass_when_corrected(self) -> None:
        ws = self.tmp / "ws"
        atoms = ws / "atoms"
        atoms.mkdir(parents=True)
        (atoms / "README.md").write_text("# atoms\n", encoding="utf-8")

        main_repo = self.init_repo(ws / "verifiably-docs")
        self.install_checker(main_repo)
        (main_repo / "README.md").write_text(
            "# docs\n\nSee [guide](https://github.com/verifiably/atoms/blob/main/docs/guide.md).\n",
            encoding="utf-8",
        )
        self.run_git(main_repo, "add", ".")
        self.run_git(main_repo, "commit", "-m", "chore: broken link")

        wt = self.tmp / "storage" / "worktrees" / "wt-check"
        self.run_git(main_repo, "worktree", "add", str(wt), "-b", "feat/check")

        for checkout in (main_repo, wt):
            broken = self.run_checker(checkout)
            self.assertEqual(broken.returncode, 1, msg=f"{checkout}: {broken.stderr}")
            self.assertIn("missing target", broken.stderr)

        (atoms / "docs").mkdir()
        (atoms / "docs" / "guide.md").write_text("# Guide\n", encoding="utf-8")

        for checkout in (main_repo, wt):
            fixed = self.run_checker(checkout)
            self.assertEqual(fixed.returncode, 0, msg=f"{checkout}: {fixed.stderr}")
            self.assertEqual(fixed.stderr, "")

    def test_absent_sibling_is_skipped_using_main_checkout_base_not_worktree_parent(self) -> None:
        ws = self.tmp / "ws"
        atoms = ws / "atoms"
        atoms.mkdir(parents=True)
        (atoms / "README.md").write_text("# atoms\n", encoding="utf-8")

        main_repo = self.init_repo(ws / "verifiably-docs")
        self.install_checker(main_repo)
        (main_repo / "README.md").write_text(
            "# docs\n\n"
            "- [atoms](https://github.com/verifiably/atoms/blob/main/README.md)\n"
            "- [nodes](https://github.com/verifiably/nodes/blob/main/README.md)\n",
            encoding="utf-8",
        )
        self.run_git(main_repo, "add", ".")
        self.run_git(main_repo, "commit", "-m", "chore: links")

        wt_parent = self.tmp / "storage" / "worktrees"
        decoy_nodes = wt_parent / "nodes"
        decoy_nodes.mkdir(parents=True)
        (decoy_nodes / "README.md").write_text("# decoy\n", encoding="utf-8")

        wt = wt_parent / "wt-skip"
        self.run_git(main_repo, "worktree", "add", str(wt), "-b", "feat/skip")

        expected_skip = "skipped: ../nodes is not checked out here; its links were not verified\n"
        for checkout in (main_repo, wt):
            res = self.run_checker(checkout)
            self.assertEqual(res.returncode, 0, msg=f"{checkout}: {res.stderr}")
            self.assertEqual(res.stderr, expected_skip)

    def test_ambient_git_hook_variables_do_not_redirect_sibling_lookup(self) -> None:
        ws = self.tmp / "ws"
        atoms = ws / "atoms"
        atoms.mkdir(parents=True)
        (atoms / "README.md").write_text("# atoms\n", encoding="utf-8")

        main_repo = self.init_repo(ws / "verifiably-docs")
        self.install_checker(main_repo)
        (main_repo / "README.md").write_text(
            "# docs\n\n[atoms](https://github.com/verifiably/atoms/blob/main/README.md)\n",
            encoding="utf-8",
        )
        self.run_git(main_repo, "add", ".")
        self.run_git(main_repo, "commit", "-m", "chore: initial")

        wt = self.tmp / "storage" / "worktrees" / "wt-env"
        self.run_git(main_repo, "worktree", "add", str(wt), "-b", "feat/env")

        other = self.tmp / "other"
        ambient_repo = self.init_repo(other / "unrelated")
        (other / "atoms").mkdir()

        res = self.run_checker(
            wt,
            extra_env={
                "GIT_DIR": str(ambient_repo / ".git"),
                "GIT_WORK_TREE": str(ambient_repo),
                "GIT_COMMON_DIR": str(ambient_repo / ".git"),
            },
        )
        self.assertEqual(res.returncode, 0, msg=res.stderr)
        self.assertEqual(res.stderr, "")

    def test_github_link_rejects_escape_outside_sibling(self) -> None:
        ws = self.tmp / "ws"
        atoms = ws / "atoms"
        (atoms / "docs").mkdir(parents=True)
        (atoms / "README.md").write_text("# atoms\n", encoding="utf-8")
        (atoms / "docs" / "guide.md").write_text("# guide\n", encoding="utf-8")
        (ws / "secret.md").write_text("# outside sibling\n", encoding="utf-8")
        (atoms / "escape.md").symlink_to(ws / "secret.md")

        main_repo = self.init_repo(ws / "verifiably-docs")
        self.install_checker(main_repo)
        (main_repo / "README.md").write_text(
            "# docs\n\n"
            "- [tree](https://github.com/verifiably/atoms/tree/main/docs/)\n"
            "- [raw](https://github.com/verifiably/atoms/blob/main/../secret.md)\n"
            "- [encoded](https://github.com/verifiably/atoms/blob/main/%2e%2e/secret.md)\n"
            "- [dot](https://github.com/verifiably/atoms/blob/main/./README.md)\n"
            "- [doubleslash](https://github.com/verifiably/atoms/blob/main/docs//guide.md)\n"
            "- [repo](https://github.com/verifiably/../blob/main/ws/secret.md)\n"
            "- [symlink](https://github.com/verifiably/atoms/blob/main/escape.md)\n",
            encoding="utf-8",
        )
        self.run_git(main_repo, "add", ".")
        self.run_git(main_repo, "commit", "-m", "chore: traversal links")

        res = self.run_checker(main_repo)
        self.assertEqual(res.returncode, 1, msg=res.stderr)
        expected_errors = [
            "README.md: invalid path in link: https://github.com/verifiably/atoms/blob/main/../secret.md",
            "README.md: invalid path in link: https://github.com/verifiably/atoms/blob/main/%2e%2e/secret.md",
            "README.md: invalid path in link: https://github.com/verifiably/atoms/blob/main/./README.md",
            "README.md: invalid path in link: https://github.com/verifiably/atoms/blob/main/docs//guide.md",
            "README.md: invalid repository in link: https://github.com/verifiably/../blob/main/ws/secret.md",
            "README.md: target escapes sibling repository: https://github.com/verifiably/atoms/blob/main/escape.md",
        ]
        for expected in expected_errors:
            self.assertIn(expected, res.stderr)
        lines = [line for line in res.stderr.splitlines() if "README.md:" in line]
        self.assertEqual(len(lines), len(expected_errors), msg=res.stderr)

    def test_relative_link_inside_repo_passes_and_escape_outside_repo_fails(self) -> None:
        ws = self.tmp / "ws"
        atoms = ws / "atoms"
        atoms.mkdir(parents=True)
        (atoms / "README.md").write_text("# atoms\n", encoding="utf-8")

        main_repo = self.init_repo(ws / "verifiably-docs")
        self.install_checker(main_repo)
        (main_repo / "README.md").write_text("# docs\n", encoding="utf-8")
        (main_repo / "notes").mkdir()
        (main_repo / "notes" / "topic.md").write_text(
            "See [root](../README.md) and [bad](../../atoms/README.md).\n",
            encoding="utf-8",
        )
        self.run_git(main_repo, "add", ".")
        self.run_git(main_repo, "commit", "-m", "chore: relative links")

        res = self.run_checker(main_repo)
        self.assertEqual(res.returncode, 1, msg=res.stderr)
        self.assertIn("../../atoms/README.md", res.stderr)
        self.assertNotIn("../README.md", res.stderr)

    def test_bare_origin_worktree_fails_closed_without_guessing_sibling_base(self) -> None:
        bare = self.tmp / "bare" / "docs.git"
        bare.mkdir(parents=True)
        self.run_git(bare, "init", "--bare", "-b", "main")
        self.assertEqual(
            Path(self.run_git(bare, "rev-parse", "--absolute-git-dir")).resolve(),
            bare.resolve(),
        )

        seed = self.init_repo(self.tmp / "seed")
        self.install_checker(seed)
        (seed / "README.md").write_text(
            "# docs\n\n[atoms](https://github.com/verifiably/atoms/blob/main/README.md)\n",
            encoding="utf-8",
        )
        self.run_git(seed, "add", ".")
        self.run_git(seed, "commit", "-m", "chore: seed")
        self.run_git(seed, "push", str(bare), "main:main")

        wt = self.tmp / "bare-wt"
        self.run_git(bare, "worktree", "add", str(wt), "main")

        res = self.run_checker(wt)
        self.assertEqual(res.returncode, 1, msg=res.stderr)
        self.assertNotIn("skipped:", res.stderr)

    def test_broken_git_metadata_fails_closed_instead_of_skipping_siblings(self) -> None:
        ws = self.tmp / "ws"
        atoms = ws / "atoms"
        atoms.mkdir(parents=True)
        (atoms / "README.md").write_text("# atoms\n", encoding="utf-8")

        outer = self.init_repo(ws / "outer")
        (outer / "README.md").write_text("# outer\n", encoding="utf-8")
        self.run_git(outer, "add", ".")
        self.run_git(outer, "commit", "-m", "chore: outer")

        broken_gitfile = outer / "broken-gitfile"
        broken_gitfile.mkdir()
        self.install_checker(broken_gitfile)
        (broken_gitfile / ".git").write_text(
            f"gitdir: {self.tmp / 'missing-gitdir'}\n", encoding="utf-8"
        )
        (broken_gitfile / "README.md").write_text(
            "# docs\n\n[atoms](https://github.com/verifiably/atoms/blob/main/README.md)\n",
            encoding="utf-8",
        )

        broken_symlink = outer / "broken-symlink"
        broken_symlink.mkdir()
        self.install_checker(broken_symlink)
        (broken_symlink / ".git").symlink_to(self.tmp / "missing-target")
        (broken_symlink / "README.md").write_text(
            "# docs\n\n[atoms](https://github.com/verifiably/atoms/blob/main/README.md)\n",
            encoding="utf-8",
        )

        incomplete_gitdir = outer / "incomplete-gitdir"
        (incomplete_gitdir / ".git").mkdir(parents=True)
        self.install_checker(incomplete_gitdir)
        (incomplete_gitdir / "README.md").write_text(
            "# docs\n\n[atoms](https://github.com/verifiably/atoms/blob/main/README.md)\n",
            encoding="utf-8",
        )

        for candidate in (broken_gitfile, broken_symlink, incomplete_gitdir):
            res = self.run_checker(candidate)
            self.assertEqual(res.returncode, 1, msg=f"{candidate}: {res.stderr}")
            self.assertNotIn("skipped:", res.stderr)


if __name__ == "__main__":
    unittest.main()
