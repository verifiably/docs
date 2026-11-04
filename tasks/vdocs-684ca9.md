---
id: vdocs-684ca9
title: Repoint links to beliefs's archived documents
status: doing
priority: 2
size: s
complexity: low
process: direct
owner: main
created: 2026-11-03T05:12:37Z
updated: 2026-11-04T15:49:02Z
started: 2026-11-04T15:44:30Z
depends: [beliefs-a92cb7]
tags: [docs]
source: beliefs-a92cb7
agent: claude-code/claude-opus-5-5
---

Removed beliefs paths (now in the private records repository, no public URL), under https://github.com/verifiably/beliefs/blob/main/: docs/guide/*.md (README, glossary, foundations, claims-and-belief, computation-and-reproducibility, identity-world-and-change, writes-operations-and-publication, contracts-and-adoption, open-questions), docs/designs/*, docs/plans/*, docs/superpowers/specs/*. Replacements in beliefs: README.md, docs/guide.md, docs/glossary.md, docs/records.md, docs/contracts.md, docs/writes.md, docs/development.md. For a link with no counterpart (a design or plan), cite the idea in prose or drop the link; do not link the records repository. Links to fix in this checkout: README.md:34 (contributor guide, docs/guide/README.md); overview.md:132 (mm30 reproduction record), 187 (glossary), 192-201 (the grouped-ideas table into docs/guide/*), 237 and 248 (open-questions, inside Where the design is heading, which beliefs's README now cites), 265 (README, still valid), 273 (adoption ledger), 278 (user and autonomy layer design), 296 and 298 (roadmap, contracts-and-adoption), 307, 310, 318 (contributor guide, open questions, glossary). Find them again with: git grep -n 'verifiably/beliefs/blob' -- README.md overview.md. Dated plans and specs here that quote these URLs are historical and stay.

## Notes

- 2026-11-03T05:12:37Z (add): created
  provenance: {"harness_session":"claude-code:ab663b65-3755-4fb8-898a-22521503c11e","harness_session_source":"CLAUDE_CODE_SESSION_ID"}
- 2026-11-04T15:44:30Z (main): started
  provenance: {"harness_session":"codex:01a1a739-eec0-7a73-acb2-01dfd3ca9423","harness_session_source":"CODEX_THREAD_ID"}
- 2026-11-04T15:44:39Z (main): Direct documentation repair: existing task supplies public replacement paths; beliefs-a92cb7 is done. Scope is README.md and overview.md, including the two science task URLs now held outside the public tree. Existing link checker and hooks stay unchanged. The task-only commit failed in hook-pre-commit on the same 25 missing targets; awaiting explicit work-in-place permission under the tasks skill record-commit rule. Planned replacements use beliefs docs/guide.md, records.md, contracts.md, writes.md, development.md and glossary.md; historical designs without public counterparts lose their links and surrounding claims are qualified. No design or implementation plan is needed.
- 2026-11-04T15:47:17Z (main): User explicitly approved repairing README.md and overview.md in place and committing with hooks enabled (this session). Replaced all 25 failing link occurrences with current public references or prose where the authority is private. Preserved the recorded scientific directions and the dated 2026-10-24 layer snapshot; qualified its historical cut reference. Updated the adjacent retired conformance-cut description from current beliefs docs/development.md. Rejected weakening/skipping the checker or linking private records: these would conceal broken public navigation. Verification: just test-fast and just hook-pre-push both exit 0, with no skipped-sibling warnings; the latter includes ops-check, ops-docs check, link checker, tasks check, and committed family check. git diff --check exits 0. Documentation-only change, no new runner tests; the link checker reports no numeric test count. No worktree or task scratch created.
- 2026-11-04T15:49:01Z (main): review: impl round 1 — verdict: accept; findings: none; reviewer: codex/gpt-6.1-sol
- 2026-11-04T15:49:02Z (main): attached: link-repair-review-report.md (1544 bytes): Independent read-only review of 2e77a9c: accepted, no actionable findings
