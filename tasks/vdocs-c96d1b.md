---
id: vdocs-c96d1b
title: Guided tours of the ecosystem with understanding checks
status: done
priority: 2
size: s
complexity: mid
process: direct
owner: feat/guided-tour
created: 2026-10-13T23:17:11Z
updated: 2026-10-29T00:30:04Z
started: 2026-10-29T00:10:06Z
completed: 2026-10-29T00:29:35Z
closed: 2026-10-29T00:29:35Z
depends: [vdocs-9ca77b, vdocs-e4318e]
parent: vdocs-d2d5ed
tags: [quick-add]
source: "mindful:thought:f8b1c13fb4502058974da40ef793bc17"
agent: claude-code/claude-opus-5-5
origin: mixed
---

## Why

Turn the two completed live-tour pilots into a reusable personal learning skill. The beliefs pilot (vdocs-9ca77b) established the check types; the atoms pilot (vdocs-e4318e) showed the method carries across domains and refined its rules. [ref:brief] sections 7 and 8 are the evidence and acceptance input, at revision 1458f7a (merged in 61bc247). This supports writing the method now; it does not establish long-term retention or effectiveness for other learners.

## Done

- A small guided-tour skill prototype is written in a vdocs worktree at skills/guided-tour/SKILL.md. It generates each live tour from current sources rather than storing repository-specific lessons or answer keys. Keep the existing personal-first scope; global installation, distribution and polishing for other users are separate decisions.
- It starts from the learner's chosen repository and existing knowledge, leads with the ecosystem goal, and follows ecosystem -> layer -> repository -> subsystem -> authority and code. If a repository declares no subsystems, use its observed package structure and state that distinction, as the atoms pilot did.
- At each stop it re-reads the sources, explains unfamiliar terms without relying on project history, lists source paths, and presents a check whose answers are supported by material already presented. Ground scoring in quoted source lines and validate examples against the domain. Shuffle items, keep one question kind per check, leave room for source-grounded side questions, and request a brief usefulness rating.
- Include explain-back, ownership, prediction and placement checks as appropriate. Finish with one kind of check drawing across stops, name the source stop for each item, and require reasons with verdicts so correct guesses do not hide misconceptions. Report verdict and reasoning gaps separately.
- Close with a short distillation of the learner's model, corrected misconceptions and remaining gaps in the conversation. Persistent storage of the distillation remains the learner's choice; do not assume a Mindful write, task or new note. File observed documentation drift in its owning project using that project's task conventions, after checking for duplicates.
- Validate skill structure with the authoring workflow's declared validator and exercise representative tour/check/scoring scenarios against the brief's observed failures: ordered answers giving away ownership; jargon requiring unpresented history; an item unsupported by presented text; correct verdict with wrong reason; a changed source between stops. Record the outcomes and any limits. Run the repository's declared checks. A third full learner pilot is not a prerequisite to this prototype.
- No written tour collection, atlas tooling, autonomy tuning, fixed quiz bank or deployment changes.

## Where to look

Read [ref:brief] sections 2, 7 and 8 first. Sections 2 and 5 retain historical observations and open questions, not current repository facts: resolve current layout and authority from overview.md, README.md, family.toml and each toured repository's identity.toml, guides and code. Use the skill-authoring instructions in force when implementing. The method and verification are established, so process is direct; size s, complexity mid covers bounded authoring and behavioral validation. Keep priority 2 and the existing parent and resolved pilot dependencies.

## Original capture

Walk the user through the codebases and systems at several scales (a guided, multiscale tour), then check understanding and distill what was learned (self-assessment). Personal learning first: work it in a vdocs worktree; if it proves useful, polish it into vdocs, or elsewhere, later.

Source: mindful:thought:f8b1c13fb4502058974da40ef793bc17

## References

- brief (input, required, kind=brief): docs/notes/2026-10-14-guided-tours-brief.md — completed pilot evidence and the ladder, check rules and refinements to carry into the skill

## Notes

- 2026-10-14T15:10:29Z (main): scope: briefed; tour format open (live agent-led tour vs written vs rendered from identity tree); parented under goal vdocs-d2d5ed; depends on pilot vdocs-9ca77b; brief: docs/notes/2026-10-14-guided-tours-brief.md
- 2026-10-23T18:53:06Z (docs/tour-pilot-findings): pilot vdocs-9ca77b done: checks that make the learner run the model (predict, placement) helped most; a closing mixed quiz exposed the only lasting misconception; tours also found stale docs in three places. Recommendation: a skill carrying the ladder, check kinds and tour rules, piloted on a second repository first; written tours rejected. See brief §7.
- 2026-10-24T00:43:14Z (main): first pilot recommends a second pilot before writing the skill; it is vdocs-e4318e, which this idea now waits on
- 2026-10-24T15:41:57Z (main): scope: briefed; checked the canonical mindful source and first pilot vdocs-9ca77b against brief revision be4a072; prediction and placement checks helped, while the mixed quiz exposed a remaining misconception; portability beyond beliefs is still unanswered, so reuse second pilot vdocs-e4318e under existing goal vdocs-d2d5ed rather than scope a skill now; retained its dependency, linked the existing brief, and made the follow-up finding and wake-note obligations explicit; brief: docs/notes/2026-10-14-guided-tours-brief.md; no new evidence warrants a handoff edit
- 2026-10-27T01:41:51Z (main): second pilot (vdocs-e4318e, atoms) done: go for the skill. The §7 rules carried to a repository with no shared domain; four refinements: explain against what the learner knows, not project history; every check answerable from presented text, with sources listed per stop; ask for a reason with each verdict (closing check: verdicts 8/8, reasons 5/8); re-read sources between stops. Result in docs/notes/2026-10-14-guided-tours-brief.md §8.
- 2026-10-27T01:51:34Z (main): scope: scoped; promoted the existing idea to todo, P2/s/mid/direct for a personal guided-tour skill prototype in a vdocs worktree; method and behavioral checks are established by both completed pilots (vdocs-9ca77b, vdocs-e4318e), brief revision 1458f7a merged in 61bc247, and the current ecosystem map/identity. Preserved the original capture, source, parent and dependencies; refreshed the existing brief reference; no duplicate tour task or attached draft spec found in open-task/document searches, and no new research, goal or handoff edit is needed. Distillation defaults to the conversation; persistent destination remains a learner choice, and global installation/distribution and autonomy tuning are outside this task. origin: filing-event stage unavailable (no creation occurrence or harness-session stamp in the record; cannot bind a filing call); older-request stage not applicable (no origin_session recorded). Canonical mindful --json show thought:f8b1c13fb4502058974da40ef793bc17 succeeded and attributes the learning request to the human: 'Teach me / walk through codebases and systems', 'Guided tour ?', 'Multiscale?', and self-assessment/distillation. Corrected current origin to mixed because that user request is retained alongside the agents' skill-prototype recommendation in brief sections 7-8 and this scoped implementation/verification work; this does not claim a matched filing transcript. Revalidated immediately before editing: idea, updated 2026-10-27T01:41:51Z unchanged, no live claim. brief: docs/notes/2026-10-14-guided-tours-brief.md
  provenance: {"harness_session":"codex:01a17b0b-6267-79e2-a182-047df07dba17","harness_session_source":"CODEX_THREAD_ID"}
- 2026-10-29T00:10:06Z (main): started
  provenance: {"harness_session":"codex:01a184fc-b1c9-7750-a00f-5ba24a94a92a","harness_session_source":"CODEX_THREAD_ID"}
- 2026-10-29T00:10:56Z (main): parked (waiting on user, decision): User: authorize the one-anchor repair in overview.md in place; agent then commits that repair separately, commits the task record, creates and hydrates .worktrees/vdocs-c96d1b-guided-tour, and implements the scoped skill. Start-record commit is blocked by the committed #current-state-2026-10-27 anchor; current target heading is 2026-10-28. No worktree, scratch directory, evidence copy, or background process was created.
  provenance: {"harness_session":"codex:01a184fc-b1c9-7750-a00f-5ba24a94a92a","harness_session_source":"CODEX_THREAD_ID"}
- 2026-10-29T00:19:30Z (main): resumed
  provenance: {"harness_session":"codex:01a184fc-b1c9-7750-a00f-5ba24a94a92a","harness_session_source":"CODEX_THREAD_ID"}
- 2026-10-29T00:19:38Z (feat/guided-tour): resumed
  provenance: {"harness_session":"codex:01a184fc-b1c9-7750-a00f-5ba24a94a92a","harness_session_source":"CODEX_THREAD_ID"}
- 2026-10-29T00:20:10Z (feat/guided-tour): Direct implementation in .worktrees/vdocs-c96d1b-guided-tour on feat/guided-tour. just setup completed (declared no-op). Baseline just test exited 0; link checker reports no test count and skips atoms, autonomy, beliefs, nodes and science because siblings are absent beside the worktree. This is partial link verification, not a fully verified baseline; main-checkout checks will cover sibling links. Scope: one self-contained skills/guided-tour/SKILL.md, a README discovery entry, and task-attached behavioral evidence. No runtime callers, exports, dependencies or deployment changes.
- 2026-10-29T00:20:55Z (feat/guided-tour): Created task scratch on titan at $WORK_ROOT/vdocs/vdocs-c96d1b/ for synthetic behavioral fixtures, prompts and returned evaluation evidence. Owner task:vdocs-c96d1b; contents mutable, not yet checkpointed.
- 2026-10-29T00:26:21Z (feat/guided-tour): Behavioral validation: five fresh control and five fresh skill-guided samples (codex/gpt-6.1-sol, medium), each exercising five synthetic fragments. Ownership shuffling improved 2/5 to 5/5 and closing per-item source-stop labels 0/5 to 5/5; all treatment cases passed. Other core behaviors already passed controls. Portable scenario substitutes __SOURCE__ at dispatch with /mnt/ssd3/work/vdocs/vdocs-c96d1b/current-source.md; that one substitution reconstructs the raw run prompt exactly. Raw prompt is a regenerable run input; retain portable scenario and fixture as task attachments. No third learner pilot or long-term learning claim.
- 2026-10-29T00:26:22Z (feat/guided-tour): attached: scenario-portable.md (2587 bytes): Behavioral scenario used in both arms; replace __SOURCE__ using the dispatch mapping in task notes
- 2026-10-29T00:26:23Z (feat/guided-tour): attached: current-source.md (396 bytes): Synthetic current source for the changed-source scenario
- 2026-10-29T00:26:24Z (feat/guided-tour): attached: rubric.md (2099 bytes): Predeclared manual behavioral rubric and authoring checklist
- 2026-10-29T00:26:24Z (feat/guided-tour): attached: baseline-results.md (3204 bytes): Five control samples: observations, failure counts and excerpts
- 2026-10-29T00:26:25Z (feat/guided-tour): attached: guided-results.md (3253 bytes): Five skill-guided samples: outcomes, excerpts and verification limits
- 2026-10-29T00:27:30Z (feat/guided-tour): Candidate 3b0e3bfd9449870f2dfcd1b766b800b6c79f49d4: declared quick_validate.py reports Skill is valid; just test-fast and just check exit 0. Worktree checker inventory is 9 Markdown files, 40 link occurrences, including 37 cross-repository occurrences skipped here. Tests emit no test count; do not equate exit 0 to cross-repository verification. Final whole-branch read-only review dispatched against cfcef11..3b0e3bf; main checkout verification will follow integration.
- 2026-10-29T00:28:44Z (feat/guided-tour): review: impl round 1 — verdict: accept; findings: none; reviewer: codex/gpt-6.1-sol
- 2026-10-29T00:28:45Z (feat/guided-tour): attached: implementation-report.md (2709 bytes): Full read-only final review by codex/gpt-6.1-sol of frozen 3b0e3bf; no findings
- 2026-10-29T00:28:46Z (feat/guided-tour): attached: review-ledger.md (1157 bytes): Round-1 review disposition, scope ruling and no deferred minors
- 2026-10-29T00:29:12Z (feat/guided-tour): Verification complete for candidate: validator, just test-fast, just check and diff whitespace check pass; independent review accepts without findings. Behavioral pack is 5 cases x 5 samples per arm, with all treatment cases passing. Raw scenario SHA-256 b59eac409dfc75e842199c601cbf66e686844b1aff241873ccebbfe0657a422c; exact reconstruction is scenario-portable.md with the one __SOURCE__ substitution recorded above. Closing session will locally merge the reviewed branch into main, verify all sibling links there, and remove its own worktree and regenerable scratch after attachment verification.
  provenance: {"harness_session":"codex:01a184fc-b1c9-7750-a00f-5ba24a94a92a","harness_session_source":"CODEX_THREAD_ID"}
- 2026-10-29T00:29:33Z (feat/guided-tour): retained: {"host":"titan","kind":"scratch","path":"$WORK_ROOT/vdocs/vdocs-c96d1b/","state":"released","verification":"verified","purpose":"Seven evidence files preserved as listed task attachments and matched by SHA-256; raw scenario verified byte-for-byte regenerable from attached portable scenario and recorded path mapping. Removed redundant copies and empty scratch directory.","next_owner":"none","cleanup_trigger":"none"}
- 2026-10-29T00:29:34Z (feat/guided-tour): retained: {"host":"titan","kind":"worktree","path":".worktrees/vdocs-c96d1b-guided-tour","state":"kept","verification":"verified","purpose":"Reviewed feat/guided-tour branch awaiting immediate local integration and main-checkout verification in this turn; evidence attached to task.","next_owner":"session:codex:01a184fc-b1c9-7750-a00f-5ba24a94a92a","cleanup_trigger":"Local merge into main, passing main-checkout checks, and removal checks in this turn"}
- 2026-10-29T00:29:35Z (feat/guided-tour): done
  provenance: {"harness_session":"codex:01a184fc-b1c9-7750-a00f-5ba24a94a92a","harness_session_source":"CODEX_THREAD_ID"}
- 2026-10-29T00:29:35Z (feat/guided-tour): Implemented guided-tour personal skill and README discovery entry in 3b0e3bf. Validator and repository checks pass with worktree sibling-link skips; five cases across five guided samples pass, independent final review accepts with no findings. Evidence and scope ruling attached; closing session integrates locally and verifies sibling links before cleanup.
  provenance: {"harness_session":"codex:01a184fc-b1c9-7750-a00f-5ba24a94a92a","harness_session_source":"CODEX_THREAD_ID"}
- 2026-10-29T00:30:04Z (main): retained: {"host":"titan","kind":"worktree","path":".worktrees/vdocs-c96d1b-guided-tour","state":"released","verification":"verified","purpose":"Fast-forward merged into main at 6ec132d; just check and just test passed from main with no skipped sibling links. No ignored files, submodules, plan workspace or host pointers found; tt-report ran. Worktree and merged branch removed; all evidence remains in task attachments.","next_owner":"none","cleanup_trigger":"none"}
