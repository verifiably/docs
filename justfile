# Front door for tests. Copy to the project root and fill in the three commands below.
# Inner loop: `just test-fast` (affected-only). Full suite: `just test`.
# Gates: `just check` at pre-commit, `just gate` in CI; pre-push runs the gate plus
# `ops-docs family check`.
# The git hooks call `hook-pre-commit` and `hook-pre-push` instead, which run the very
# same commands under their own target names. Hook cost is the number this setup exists
# to measure, and it is invisible if the hooks record as `check` and `test`.
# Adoption: copy templates/githooks/ to .githooks/ and run
# `git config core.hooksPath .githooks`; append templates/gitignore to .gitignore so the
# fallback log directory `.tt/` is never committed; vendor ops bin/tt as tools/tt and ops
# bin/ops-check as tools/ops-check; vendor ops bin/ops-docs as tools/ops-docs and copy templates/identity.toml, templates/README.md, and templates/AGENTS.md (reference: docs/project-guides.md). The check command runs ops-check first: the shared
# hygiene checks (doc references exist, no Dropbox conflicted copies) in milliseconds.
# Every recipe runs through the vendored timing wrapper so the run is recorded. The
# wrapper counts tests from stdout; if the runner reports on stderr (python unittest
# does), end that command with `2>&1`.
# Reference: ops docs/tooling.md.
# Recipe lines are not echoed: the wrapper records every command it runs, `tasks check`
# is silent when clean, and a clean commit should print nothing. `just --verbose` shows them.
set quiet

tt := "python3 tools/tt"

# The three commands, each written once. Recipes and hooks all run these, so a hook can
# never drift from the gate it is supposed to be. Avoid single quotes inside them.
# With no affected-only mechanism, set fast_cmd to the same command as test_cmd and say
# so here (this repository has none: both run the link checker and its unit tests); the target must always exist and the report shows the gap as equal durations.
fast_cmd := "python3 scripts/check_links.py && python3 -B -m unittest discover -s tests --durations 10 2>&1"
test_cmd := "python3 scripts/check_links.py && python3 -B -m unittest discover -s tests --durations 10 2>&1"
check_cmd := "python3 tools/ops-check && python3 tools/ops-docs check && python3 scripts/check_links.py && tasks check"

# What a fresh checkout or worktree needs before the suite can run: dependency installs
# (npm ci, uv sync) and any gitignored inputs the tests read, hydrated from the main
# checkout or a store. Idempotent; safe to rerun. The worktree convention runs it right
# after `git worktree add`, so a suite that fails before `just setup` is an unhydrated
# tree, not a bug. Recorded like the gates, because setup that recurs is a cost.
# Start with `just work-link` naming the directories this project generates
# (.venv, target; never node_modules), then install. In a Dropbox checkout,
# finish each install that creates a directory work-link does not cover
# (node_modules, caches) with the native ignore command on it, e.g.
# `npm ci && attr -s com.dropbox.ignored -V 1 node_modules`. Reapply after
# installation: package managers can replace the directory and lose its
# attribute. Build output (dist, build, .svelte-kit) is the same case: a build
# that removes its output directory ends by marking the new one, and one that
# can empty the directory instead keeps the attribute. Dots' dropbox-ignore-flux
# catches both kinds only every two hours. Use explicit, audited paths; never
# ignore source parents. Linux needs attr installed. Attribute failures must
# fail setup, not be swallowed.
# Nothing to install and no generated directories: setup is a no-op.
setup_cmd := "true"

# Affected-only: the inner loop.
test-fast:
    {{tt}} test-fast -- sh -c '{{fast_cmd}}'

# The full suite.
test:
    {{tt}} test -- sh -c '{{test_cmd}}'

# Seconds, not minutes: format, lint, typecheck, tasks check.
check:
    {{tt}} check -- sh -c '{{check_cmd}}'

gate: check test

# Regenerate identity regions in README.md and AGENTS.md, and the README status region,
# from identity.toml and the tracker. The only thing that edits those regions; `check`
# refuses a commit while they are out of date.
docs:
    {{tt}} docs -- python3 tools/ops-docs write

# Ask work-link to put the named generated directories (.venv, target; never
# node_modules) off the synced tree behind in-tree links. Absent command: this machine
# has no dotfiles, entries stay in-tree, exit 0. Present: its own exit status,
# so unavailable storage fails setup instead of rebuilding in-tree.
work-link *names:
    {{tt}} work-link -- sh -c 'if command -v work-link >/dev/null; then work-link --ensure {{names}}; fi'

# Make this checkout runnable. Run once after `git worktree add`; rerun after a
# dependency change.
setup:
    {{tt}} setup -- sh -c '{{setup_cmd}}'

# What the pre-commit hook runs: `check`'s command under its own hook target.
hook-pre-commit:
    {{tt}} hook-pre-commit -- sh -c '{{check_cmd}}'

# What the pre-push hook runs: the same commands as `gate`, under one hook target. This
# repository is the verifiably family home, so the push also judges every member's
# committed tools/family.toml against family.toml (ops docs/project-guides.md, Family adoption).
hook-pre-push:
    {{tt}} hook-pre-push -- sh -c '{{check_cmd}} && {{test_cmd}} && python3 tools/ops-docs family check'
