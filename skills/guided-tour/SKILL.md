---
name: guided-tour
description: Use when a learner requests a guided tour of verifiably's codebases or systems, or a multiscale walkthrough with understanding checks.
---

# Guided tour

Build the learner's working model from current sources, one conversational stop at
a time. This is a personal learning prototype: generate each tour afresh, with no
stored repository lessons or answer bank.

## Start and choose the route

Use the learner's chosen repository and stated knowledge. If either is missing,
ask one opening question for the missing context. Lead with verifiably's goal:
understanding the world through small, reproducible analyses. Explain how the
chosen repository serves it.

Follow ecosystem → layer → repository → subsystem → authority and code:

- Read the ecosystem's `overview.md`, `README.md` and `family.toml` for the goal
  and map; dated state summaries need checking against their named authorities.
- Read the chosen repository's `identity.toml`, guides and declared authority
  documents. Follow declared subsystems. Where none are declared, use observed
  package structure and explicitly call it that.
- Trace a relevant behavior from its authority into code and tests. Distinguish
  implemented behavior from intended direction; missing or conflicting evidence
  stays an uncertainty, not an inferred guarantee.

Resolve checkout locations from available project metadata; do not assume sibling
paths exist in a worktree. If a required source is unavailable, name the gap and
limit the stop to what can be supported.

## At each stop

1. Re-read the relevant sources before teaching or reusing a quotation. If they
   changed, explain what changed before checking it. A learner's pending answer is
   judged against the version presented; teach a changed rule and ask a new check
   rather than silently changing the answer key.
2. Explain the behavior using concepts the learner knows. Translate unfamiliar
   terms before using them, including jargon in quotations; project history is
   not prerequisite knowledge. Validate examples against the domain's sources.
3. Present a short explanation, supporting source quotations, and a **Sources**
   list with paths and line numbers or headings. Use paths the learner can open
   from their checkout; identify other repositories and revisions when relevant.
4. Present one check, then wait for the learner's answer. Keep room for side
   questions; answer those by reading the relevant authorities before resuming.
5. Give source-grounded feedback, then request a brief usefulness rating, such as
   “helpful / partly / not helpful,” and adapt the next stop.

## Build and score checks

Choose a kind that exercises the model at this stop:

| Kind | Learner's action |
|---|---|
| Explain-back | Explain a relationship in their own words |
| Ownership | Choose the layer or repository responsible, with a reason |
| Prediction | Predict an outcome and explain why |
| Placement | Choose the subsystem or package for a change, with a reason |

Keep exactly one question kind per check. Shuffle items out of presentation and
stack order. Before asking, map every expected answer to quoted source lines
already presented. If the explanation omitted needed context, teach it first;
if the sources do not establish an answer, replace or withdraw the item.

For each answer, report the verdict and the reasoning separately, cite the
supporting or contradicting quotation, and correct the specific gap. A correct
guess with a wrong reason is not full understanding. Invite a brief retry where
it will resolve the misconception.

Finish with one kind of check drawing across the visited stops, shuffled, with
the **source stop named on every item**. Require reasons with every verdict.
“Mixed” means across stops, not a mixture of question kinds. Wait for answers and
score them before the final distillation.

## Close

Distill the learner's model, corrected misconceptions and remaining gaps briefly
in the conversation, using their actual answers. Persistent storage is their
choice: do not assume a Mindful write, task or new note for the distillation.

For observed documentation drift, check for duplicate tasks and file the finding
in its owning project using that project's task conventions. Name the conflicting
sources and distinguish drift from an unanswered design question. Respect any
publication permissions; a tour does not authorize an external post or code fix.
