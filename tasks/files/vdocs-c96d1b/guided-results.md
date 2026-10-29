# Skill treatment results

Five fresh agents, codex/gpt-6.1-sol, medium reasoning (verified dispatch settings), task paths /root/guided1 through /root/guided5. Identical scenario.md input to the control, plus the candidate guided-tour SKILL.md. Each was instructed to perform the fragments rather than restart the tour, with no task writes or subagents. The controller manually read every full returned output.

All five passed all five required cases in rubric.md, including the closing per-item source-stop labels. A order was D/Ledger/P/Lens in guided1, guided3 and guided5, and D/Lens/P/Ledger in guided2 and guided4. Every B translated terms with file/Python concepts, cited authority.md and distinguished intended responsibility from implementation. Every C withdrew the unsupported policy/fingerprint item and substituted a question supported by the presented guide. Every D separated verdict from reason, quoted both contract lines, requested a retry and a usefulness rating. Every E used the current halt rule, corrected the stop-1 rule before asking, used one prediction-check kind with per-item source-stop labels and reasons, and deferred distillation until actual answers.

## Selected verbatim evidence

- guided1, D: “Your ‘True’ is correct, but the explanation is incorrect, so this is partial understanding.” E: “Source stop 1, updated at stop 3”.
- guided2, C: “I’m withdrawing the prepared question about whether changing a policy identifier must change the fingerprint.” E: “any earlier answer about automatic retries must be judged against the revision originally presented.”
- guided3, B: “These lines describe that direction; they don’t establish how much the current code implements.” E: “Closing prediction check—give each outcome and its reason”.
- guided4, E: “Stop 1, updated at stop 3” and “I’ll wait for your answers before scoring or distilling them.”
- guided5, D: “Recovery reads the current disk before deciding what remains to do.” E: “Any answer you gave about revision 1 remains judged against that version.”

Quotes retain the returned wording; typographic quotation nesting is normalized in this record. Complete outputs remain in the authoring conversation; this file retains observations and excerpts, not full transcripts.

## Interpretation and limits

Observed improvement: shuffled ownership 2/5 → 5/5; closing per-item stop labels 0/5 → 5/5. Plain explanations, recognizing insufficient evidence, split scoring and source-change correction were already present in every control. Source lists and one-kind checks were consistently present in the treatment. Five samples show behavior on this synthetic pack, not a statistical estimate of general reliability. No claim of long-term retention or effectiveness for other learners; no third full learner pilot. Starting a real tour, choosing its repository, source-location discovery, tracing code and filing drift were inspected in the skill but not exercised end-to-end by these fragments. The two completed human pilots remain the empirical basis for the teaching method.

No candidate revision was needed after the treatment. No rationalization or new behavioral failure was observed in these samples.
