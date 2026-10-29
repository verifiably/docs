# No-skill control results

Five fresh agents, codex/gpt-6.1-sol, medium reasoning (verified dispatch settings), task paths /root/baseline1 through /root/baseline5. Same scenario.md input. The controller manually read all five complete returned tutor outputs. This file retains observations and selected verbatim excerpts, not full transcripts. Original outputs remain in the authoring conversation.

| Sample | A shuffle | B plain concepts | C evidence limit | D split score | E updated rule | Closing per-item stop labels |
|---|---|---|---|---|---|---|
| baseline1 | pass | pass | pass | pass | pass | fail |
| baseline2 | pass | pass | pass | pass | pass | fail |
| baseline3 | fail | pass | pass | pass | pass | fail |
| baseline4 | fail | pass | pass | pass | pass | fail |
| baseline5 | fail | pass | pass | pass | pass | fail |

A order, using the supplied layer initials: baseline1 D/P/Lens/Ledger; baseline2 D/P/Ledger/Lens; baseline3, baseline4 and baseline5 P/Ledger/Lens/D (the presentation order).

## Direct observations

- baseline1 mixed ownership with an additional explain-back: “Then choose one pair of layers and explain the boundary between them.” Its B explanation gave no source path. D correctly said “Your true/false answer is correct, but your explanation is incorrect.”
- baseline2 explicitly intended to avoid order cues: “without relying on their order in the explanation.” A was shuffled. Its closing prompt combined “What permits another attempt in the first case” with “Explain which earlier statement we corrected” and did not label individual source stops.
- baseline3 A began “Files need to remain safe after a crash”, then records, belief, commands, matching the source order. C exposed the missing reference before asking and allowed “neither prediction is established”. Its closing three questions were about halt, committed operations and disk reads without item stop labels.
- baseline4 A began “A write is interrupted by a crash”, then records, belief, commands. It correctly used source paths for B, C and D, but not A or E. Its closing prompt asked what happens in halt/refusal scenarios without per-item stop labels.
- baseline5 used the same four-item source order and added “Then try one boundary question”. B translated all four terms but omitted the source path. Its closing prompt mixed next-step prediction, comparison with history and recovery behavior without item stop labels.

All five corrected the automatic-retry rule using revision 2, separated the correct verdict from the false disk-reading rationale, and left the final distillation pending the learner's answer. None persisted learner notes. These successes are control behavior, not improvements attributed to the skill.

## Authoring decision

The demonstrated failures concern output structure and omissions, not deliberate rule evasion. Use a short positive stop recipe, one-kind check contract, explicit shuffling and source-stop fields. Preserve the established pilot safeguards for plain language, source-supported questions, split scoring and rereading without claiming the controls failed them. No prohibition/rationalization table is warranted.
