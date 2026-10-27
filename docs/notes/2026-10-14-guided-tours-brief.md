# Guided tours of the ecosystem — brief

Scoping handoff for vdocs-c96d1b (source: mindful thought `f8b1c13f`). Written
2026-10-14.

## 1. Problem

The user wants to understand the verifiably codebases and systems well enough to steer
them, not only to read about them. The idea: an agent walks them through the
ecosystem at several scales (a guided, multiscale tour), pauses to check what has
been understood, and closes by distilling what was learned (self-assessment). Personal
learning comes first; polishing the result into this repository, or elsewhere, waits
until it has proved useful.

## 2. Current behaviour and evidence

- No tour exists. Nothing in this repository or its notes mentions one.
- The ecosystem already has a written ladder of scales, each with a named owner:
  1. **Ecosystem**: `overview.md` (266 lines), goal first, then the layers.
  2. **Layer**: the repository map in `README.md`, whose layer column is each member's
     label in `family.toml`.
  3. **Repository**: each member's `identity.toml` (an 80-character purpose, an
     abstract of at most three sentences, and `authority`, the design documents that
     decide what is built), rendered into its `README.md` and `AGENTS.md` by
     `ops-docs`.
  4. **Subsystem**: package READMEs under `python/` and `ts/` in nodes and beliefs,
     and `python/` in atoms. None is declared yet; vdocs-946c49 declares them, which
     gives each one its own purpose and abstract.
  5. **Design and code**: the `authority` documents, then the code they govern.
- `ops-projects` renders the cross-project block from the same identity files. The
  on-demand atlas planned in ops's project-guides design §9 (step 5) is not built:
  `ops-projects` has `render`, `pull`, `write`, `register`, `link` and `check`, and
  no `atlas`.
- The source thought also holds a separate idea: autonomy defaults tuned from real
  data, with the system pausing to check the user's understanding or their agreement
  with what they intended. This idea captured only the tour; the autonomy idea has no
  task here or in autonomy.

## 3. Constraints

- **Ecosystem level only** (this repository's `AGENTS.md`): a repository's own
  mechanics live in its own guide. Written tours here would restate kernel detail,
  which is how it drifts.
- **The goal comes first**: understanding the world from small, reproducible analyses.
  A tour that starts from the machinery breaks the overview's own rule.
- **Personal first** (the idea's body): work it in a worktree here, and commit nothing
  shared until it has proved useful.

## 4. Alternatives

- **A. A live tour, led by an agent (lean).** One session walks down the ladder in §2,
  reading the identity files and authority documents as it goes, and at each scale
  stops for a check: explain it back, predict what a command will do, or say which
  repository owns a behaviour. It ends with a short distillation. Nothing is written
  ahead of time, so nothing drifts. Whatever works can become a skill later.
- **B. Written tours in this repository** (`docs/tours/<scale>.md` with check
  questions). These are reusable by other people, but they restate what the members'
  guides own, against the ecosystem-level rule, and go stale with every design
  change.
- **C. Tours rendered from the identity tree**: the atlas plus generated questions.
  This stays current by construction, but it depends on the unbuilt atlas, and it is
  tooling before anyone knows what a good tour looks like.

## 5. Unanswered questions

- Which scales and which repositories come first, and whether "codebases and systems"
  reaches past verifiably into the shared tooling (ops, tasks, lore)? **Answered for the
  pilot:** beliefs, verifiably only. Later tours are open.
- What kind of check helps: quiz questions, explaining it back, predicting behaviour, or
  choosing between options? **Answered by the pilot**; see §7.
- Where the distillation lands: a mindful thought, a note here, or a task? **The user,
  after the pilot**; still open, so the pilots' distillations are §7 and §8 here.
- Whether the tour's checks share a mechanism with autonomy's pausing to check
  understanding, from the same thought? **The user**; it would be filed in autonomy if
  it is pursued.

## 6. Proposed decomposition

- **vdocs-9ca77b** (under goal vdocs-d2d5ed): pilot one live tour (alternative A) over one repository and
  record what worked. vdocs-c96d1b waits on it.
- vdocs-946c49, already scoped, adds the subsystem scale. The pilot does not need it.

## 7. Pilot result (vdocs-9ca77b, 2026-10-14 to 2026-10-23)

One live tour of beliefs (alternative A), five stops down the ladder in §2, one check
per stop. Ratings are the user's; scores are against the sources the tour quoted.

| Stop | Check kind | Score | Rating |
|---|---|---|---|
| 1. Ecosystem | explain it back | right in substance, two refinements | helped |
| 2. Layers | choose the owning repository (A–F) | 5 of 6 | a little helpful |
| 3. Repository | predict what happens (P1–P4) | 2 right, 2 half right | useful |
| 4. Subsystems | which tree a change lands in (W–Z) | 3 of 4 | useful |
| 5. Design and code | mixed quiz over all stops (Q1–Q4) | 1 right, 1 half, 2 wrong | not rated |

**Which checks helped.** Prediction and placement checks rated highest. They make the
learner run the model rather than recall it, and their misses were informative. The
ownership check gave its answers away by listing the items in stack order. The closing
mixed quiz was the only check that exposed a lasting misconception: certification
states (`independent`, `not-certified`) were read as belief results, and "no evidence"
was still answered as zero after stop 3 had corrected it. A late mixed check is worth
keeping for that reason.

**What the learner brought.** Unprompted side questions ("what is the shared
encoding?", "what is an assessment, and does it relate to association?", "does effect
size count?") were as valuable as the checks: each sent the tour into the authority
documents, and one exposed a term the repository names but never defines. A domain
correction came the other way: mm30 is a meta-analysis over many datasets, not one
dataset, so it was a poor example for independence.

**Rules for the next tour.**

- Shuffle check items; never list them in the order the material was presented.
- Keep one kind of question per check. A "what happens" item inside a "where does it
  land" list was answered as a placement.
- Ground every check answer in a quoted source line, and check each example against
  the domain before using it.
- End with a mixed check across all stops.
- Leave room for the learner's side questions, and answer them from the authority
  documents rather than from memory.

**Tours also audit the docs.** Preparing the stops found stale state claims in three
places, none caught by any check: this repository's overview (autonomy "Designed, not
started"; vdocs-aabed7), beliefs' contributor guide (the same claim; beliefs-4dfe18)
and beliefs' subsystem READMEs (beliefs-e3ca2a, filed independently the same day). The
encoding term with no glossary entry is in beliefs-4dfe18.

**Did it meet the question?** Partly. After the tour, the learner could name which
repository owns a behaviour (5 of 6, then right again in the quiz) and predict the
kernel's main rules for identity and independence. The exact shape of a belief result
was still shaky at the end.

**Recommendation: a skill, not written tours.** The method is portable and the
content is not: every stop was built from the identity files and authority documents
at the time of the tour, which is what found the drift. Written tours (alternative B)
would have restated the stale claims. The skill should carry the ladder in §2, the
check kinds above, the rules for the next tour, and a step that files each drift
finding as a task in the project that owns it. Pilot it on a second repository before
writing it, to see whether the rules generalise beyond beliefs.

## 8. Second pilot (vdocs-e4318e, 2026-10-24 to 2026-10-26)

One live tour of atoms, chosen as the repository furthest in domain from beliefs, run
under the rules in §7. Five stops down the ladder in §2; stop 4 used atoms' five Python
packages, since atoms declares no subsystems. Each check's answer key (for check 1, its
sources) was recorded on the task when the check was presented. Ratings are the user's;
scores are against the sources the tour quoted.

| Stop | Check kind | Score | Rating |
|---|---|---|---|
| 1. Ecosystem placement | explain it back | right on the contract; one wrong claim (Dropbox across hosts, a stated non-guarantee), one half right (several agents: one host only), two refinements | helpful |
| 2. Layers | choose the owning layer (A–G, shuffled) | 7 of 7 | useful |
| 3. Repository | predict what happens (P1–P5) | 3 right, 2 half right | helpful |
| 4. Subsystems | which package a change lands in (K–P) | 5 of 6 | helpful |
| 5. Design and code | closing check across all stops: true or false, with a reason (Q1–Q8) | verdicts 8 of 8, reasons 5 of 8 | challenging, but helpful |

**Which rules held.** The rules in §7 carried to a repository with no shared domain:

- Shuffling held: the ownership check no longer gave its answers away.
- One kind of question per check held, the closing check included. "Mixed" there meant
  mixed across stops, not mixed in kind.
- Quoted sources held. Checking examples against the domain had a weaker test than in
  beliefs: atoms' examples were file scenarios (a sync client creating a file, an editor
  save after a crash, before recovery), checked against the effect contracts before use,
  and the learner raised no correction.
- The closing check exposed what the earlier ones missed. Every verdict was right, but
  three reasons were wrong or incomplete. Q1 cited the rule that a halt after
  `COMMITTED` never rolls back, not that a halt is never re-run on its own. Q4 held that
  a refusal restores every declared path, but it keeps another writer's file. Q6 held
  that recovery never reads the disk, but it decides from fresh observations.
- Side questions were again as valuable as the checks. They led to most of the drift
  findings below.

**What changed.**

- *Explain against what the learner knows, not the project's history.* Stop 1 quoted
  atoms' design on "each consumer re-implements ordering, ownership tracking, and
  rollback … That split is the defect". That wording only makes sense against
  proto-science's code. The learner had to ask what a consumer, ordering, ownership and
  the split meant. Grounding an answer in a quoted line does not mean quoting its jargon
  untranslated.
- *Every check item is answerable from what the tour presented, and each stop lists its
  sources.* The learner asked whether the closing check was meant to be answerable from
  the tour's text alone. It was meant to be, but the answers were in stops 3 and 5 and
  in the scoring of P3, Q1's in a single line. Each stop should end with the paths it
  drew on, and the closing check should name the stop each item draws on.
- *Ask for a reason with each verdict.* Verdicts alone would have scored the closing
  check 8 of 8 and hidden all three gaps.
- *Re-read a source before quoting it at a later stop.* atoms' README lead was rewritten
  by another session during the tour (atoms-dd5a5e), between stops 1 and 3, and again
  while the closing check was open (atoms-783fc4).

**Tours also audit the docs.** Filed in atoms, with their state on 2026-10-26:
atoms-dd5a5e (state the problem against what a newcomer meets; done), atoms-783fc4 (the
new lead's "as one step" reads as atomic visibility; widened to the recovery contract
and the role beside nodes; done), atoms-46cc25 (README layout omits `atoms.chain`; the
package description and the coordinator docstring lag the code; done), atoms-c0220c
(design §12.2 cites §15 for a seam §15 never mentions; done) and atoms-495445 (raised
as: no task tracked nodes adopting atoms; rescoped to whether Mindful needs atoms-backed
execution; open). The learner's wider point, that dated design specs and plans should
leave project repositories in favour of typed current documents (standards, data models,
protocols), is recorded on ops-9a11f4 and lore-666ce3.

**Did it meet the question?** Yes. The method transferred without changes to its ladder;
the closing check became true or false with a reason, and the four rule changes above
are refinements, not corrections. After the tour the learner could place behaviour by
layer and package (7 of 7, 5 of 6) and predict commit, halt and crash-rollback outcomes
(P1, P2 and P5 right; P4 half right). Refusal was half right in both P3 and Q4. What
stayed shaky was the exact reach of each outcome: what a refusal restores, and what
clears a halt.

**Recommendation: go.** Write the skill vdocs-c96d1b would scope, carrying the ladder in
§2, the check kinds and rules in §7 with the four changes above, and the drift-filing
step.
