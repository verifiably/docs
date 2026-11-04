# Link repair review

Type: report; document types 1.

What this change does: Repairs the 25 missing public-document link occurrences in README.md and overview.md. It replaces archived references with current public guides or prose and updates the adjacent description of the retired conformance-cut process.

Reviewed revision: 2e77a9c2c3a3efe2a283d76ae700adc111fc789f against its parent. Verified reviewer identity: codex/gpt-6.1-sol.

Strengths:

- Replacement links lead to sections that explain the corresponding concepts; the mm30 walk supports the overview's example.
- A read-only check of the frozen files verified all 32 public sibling link occurrences, including every anchor. The parent contains exactly 25 missing target occurrences.
- No replacement points into private records. The scientific directions and dated 2026-10-24 layer snapshot remain intact.
- The description of current kernel checks agrees with beliefs' development guide. Checker and hook behavior are unchanged.

Actionable findings: None at Critical, Important or Minor severity.

Declined to judge: Broader ecosystem accuracy and sibling documentation defects are outside this repair's scope. Remote GitHub availability and CI were not checked because this review permits local inspection only; the controller's recorded hook results were not independently rerun.

Verdict: accept. Ship.

Not checked: Network availability, remote publication state or a broader ecosystem audit. Public URLs still depend on the corresponding sibling documents being published.
