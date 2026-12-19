# Overview

## In brief

verifiably is an effort to improve our understanding of the world by building
it up from small, reproducible data analyses. Each analysis is a building block:
a precise question asked of real data, recorded completely enough that anyone
can run it again and get the same answer. Blocks are combined to map what is
known about a topic, to see whether the same pattern appears across independent
experiments, and to find where more work would teach us the most. Throughout,
the data lead: a claim gains weight only from analyses of data we actually have,
never because a paper, a person, or an AI said so.

- **Understanding is built from analyses, not assertions.** Each block is one
  analysis of one dataset, small enough to check.
- **Confidence comes from agreement across experiments.** One careful analysis
  can still mislead. The same pattern in several independent datasets, perhaps
  measured in different ways, is much harder to explain away.
- **Unverified claims are kept out.** A paper is recorded as what someone wrote,
  not as fact, and categories or labels invented by a person or an AI never
  become part of what a record means.
- **Every block can be traced and repeated.** Which data, which code, which
  settings, and what came out are all on the record, and nothing is quietly
  overwritten.
- **People and agents work on the same ground.** The same records, commands,
  and rules serve a researcher at a terminal and an agent running unattended.

## Where it starts from

Most computational research, in bioinformatics as elsewhere, lives in a project
directory: the scripts and notebooks, the data files they read, and the tables
and figures they write. It works, and it is where the trouble starts. Questions
that such a project cannot answer, once it is more than a few weeks old:

- **Which exact data and code produced this number?** The figure came from a
  table, the table from a script, the script from a file someone cleaned by hand
  two years ago. The chain exists in a person's memory, if at all.
- **Would it come out the same if run again?** The environment has moved on, a
  dependency changed its defaults, a path points at a file that has since been
  replaced. "It ran" is not "it reproduces".
- **Does this claim rest on data, or on a paper?** A statement copied from a
  review sits in the notes with the same weight as a result measured here, and
  nothing marks the difference.
- **How many independent pieces of evidence are there, really?** Three scripts
  over one cohort agree with one another; that is one observation, not three.
- **What did we believe before, and why did it change?** A result that looked
  wrong was fixed by editing the file. The earlier version, and the reason for
  the change, are gone.
- **What happened when the run died?** A job killed half-way, or a sync client
  writing while a script wrote, leaves a directory in which nobody can say which
  files are finished, which are half-written, and which are someone else's.
- **Could an agent do this unattended, and would we trust what it wrote?** The
  same questions, asked about a program nobody watched.

verifiably answers those questions layer by layer, from the disk up. `atoms`
answers the one about the dead run: a change to many files is finished, undone, or
halted with its evidence preserved, never silently half-done. `nodes` stores
records and the relations between them in one on-disk format, with no scientific
meaning of its own. `refs`, above nodes and below the domain profiles, lets a
record carry identifiers drawn from established vocabularies, each pinned to a
vocabulary release; it only parses, validates and records them. `beliefs` holds the
scientific rules that answer the first five: which data and code each result rests
on, whether a run came out the same again, that only a checked analysis of data in
hand counts and a paper's statement never does, how many results are independent of
one another, and that history is only ever added to, so an earlier version and the
reason it changed are never lost. `science` is the set of commands a person or a
coding agent runs to do that work, every write a record the kernel checks and every
read naming the records it used. `autonomy` says what may run unattended and under
what limits, and runs it through the same commands, so what an agent writes is
checked exactly as a person's work is. The rest of this overview builds those
answers up from the goal; [the layers of the stack](#the-layers-of-the-stack) names
the six repositories and the state of each.

## What it is for

The building blocks are useful in four ways:

- **Mapping the landscape** around a topic, system, question, or hypothesis:
  what has been analysed, on which data, with what result.
- **Aggregating analyses** into a sturdier picture than any single one gives,
  and from there towards more complex questions — a form of meta-analysis in
  which every contributing analysis can itself be checked.
- **Finding gaps**: where understanding is thin, where results disagree, and so
  where additional effort is most likely to pay off.
- **Giving humans and agents a common substrate** to work on, with the same
  guarantees whoever does the work.

## Why build from reproducible blocks

Even an unbiased analysis of one experiment can reach the wrong conclusion: a
quirk of one cohort, a batch effect, or plain chance. What earns plausibility is
seeing the same pattern emerge again and again, across experiments and across
kinds of data. For that agreement to mean anything, three things must hold for
every block:

- **We know exactly what it rests on**: the precise data, code, and settings.
- **It gives the same answer when run again from scratch**, so the result is a
  property of the data and the method, not of one machine on one day.
- **It is independent of the blocks it agrees with.** Two analyses of the same
  dataset are one observation, not two, and must be counted once.

Most of the machinery in this guide exists to make those three properties
checkable rather than assumed.

## What is kept out

The system is built to stop unverified material from quietly becoming part of
what we believe.

- **Literature as a source of truth.** A paper's statement is recorded as a
  *source assertion*: useful for deciding what to look at, never evidence by
  itself, because nothing in it can be re-run.
- **Ad hoc categories and labels.** Genes, diseases, and cell lines are named
  by the identifiers of established ontologies rather than by names chosen for
  one analysis. Those identifiers are choices too: people and algorithms drew
  the categories and named them, and ontologies are revised, split, and merged.
  An ontology is a shared, citable reference, not ground truth. Human-readable
  labels are computed for display and never stored or used to identify
  anything. A term enters the shared vocabulary only when separately
  built collections agree on it and some rule actually uses it. When two records
  might name the same thing, that is recorded as an attributed, graded claim,
  never an automatic merge.
- **Results nobody can repeat.** An analysis counts only after it has been run a
  second time from scratch and matched.
- **Quiet revisions.** Records are never edited in place. A changed analysis is
  a new version, and the earlier one and its results stay visible.
- **Double counting.** Analyses that share data are recognised as dependent and
  counted once.

## One building block, start to finish

The clearest way to meet the machinery is to follow one block through it. This
is a real run — the mm30 reproduction
([worked walk](https://github.com/verifiably/beliefs/blob/main/docs/guide.md#from-held-data-to-a-belief)).
Terms in **bold** are the record types the rest of the guide explains.

1. **Write the question down precisely.** "Does disease stage progression
   increase PHF19 gene expression in multiple myeloma?" is recorded as a
   **proposition** with explicit parts rather than as a sentence: the
   relationship (*affects*; the guide calls this the *operator*), the two things
   it relates (disease stage, and the protein PHF19), the direction asserted
   (*increases* rather than *decreases*; the *polarity*), and what kind of claim
   it is (a cause-and-effect claim rather than, say, a mere association; the
   *claim layer*). Because those
   parts are the claim's identity, rewording the sentence changes nothing.
2. **Get the data in hand.** The expression matrix (GEO series GSE179929,
   6,154,181 bytes) is copied from a local file into a store and fingerprinted
   by its hash. A **holdings observation** records that exactly these bytes were
   found there, and the **dataset** naming them becomes *held*. A dataset that
   only names a file nobody has is *declared*: a real record, but one that
   cannot support anything until an observation finds its bytes.
3. **Describe the analysis.** An **analysis spec** records which comparison is
   made (PHF19 in progressive disease against newly diagnosed disease), how the
   output is read as a verdict, and what counts as "the same result" when the
   analysis is repeated. It is recorded before the run, so the run can be checked
   against a fixed description. It is not a promise that cannot change: if the
   data show the analysis should be different, you record a new version. A new
   version cannot quietly drop an earlier attempt whose repeat failed on the
   record, so what was tried stays visible.
4. **Run it in a sealed box.** A Snakemake workflow runs inside a sandbox that
   sees only the captured code, software, and data, with no network. The **run**
   record keeps all of that and the outputs.
5. **Read off the result.** The spec's rule reads the output (a rank comparison,
   z = 1.16, p = 0.25) and records an **assessment** of the proposition:
   `inconclusive`.
6. **Check that it reproduces.** The analysis is run again from scratch in a
   fresh environment and the two runs are compared. This second run is a check,
   not a second piece of evidence: it must give the same result. The
   **verification** records that it did, in a clean environment — the only
   setting strong enough to let the assessment count.
7. **See what it adds up to.** Every checked, independent assessment of the
   proposition is combined into a **belief**. Here there is one, and it points
   neither way, so the answer is `NoBelief(no-directional-outcome)` — an honest
   "no evidence either way", never a fake zero. As blocks from other datasets
   accumulate, each checked and independent one adds its direction. A computed
   belief names the policy it used and a digest of every record it read; a
   `NoBelief` names its reason.

```text
proposition ◀──assesses── assessment ──produced_by──▶ run ──observes──▶ held dataset
     │                        ▲
     │                        └──verifies── verification   (the run repeated from scratch
     │                                                       and compared; a clean-environment
     │                                                       match admits the assessment)
     │
     └── belief   (computed on request over the proposition's admitted assessments)

source ◀──anchored_in── source assertion   (a paper's statement: recorded, no route to belief)
```

## The main ideas, grouped

Each term links to the page that explains it; the [glossary](https://github.com/verifiably/beliefs/blob/main/docs/glossary.md) has
one-line definitions.

| Question | Records and ideas | Explained in |
|---|---|---|
| What do we claim? | **proposition** (a typed claim), **composite** (a structure over claims, such as a causal diagram), **source assertion** (what a paper said) | [Claims and belief](https://github.com/verifiably/beliefs/blob/main/docs/guide.md#claims-and-belief) |
| What data do we have? | **dataset**, **holdings observation**, *held* versus *declared* | [Datasets, sources and holdings](https://github.com/verifiably/beliefs/blob/main/docs/records.md#datasets-sources-and-holdings) |
| What did we do? | **analysis spec**, **run**, **verification**, **assessment** | [Runs and reproducibility](https://github.com/verifiably/beliefs/blob/main/docs/guide.md#runs-and-reproducibility) |
| What do we conclude? | **belief**, calculated on request under a named policy | [Beliefs](https://github.com/verifiably/beliefs/blob/main/docs/records.md#beliefs) |
| How do we change our minds? | **supersession** (a better version), **retraction** (a withdrawal), both additive | [Worlds, identity and change](https://github.com/verifiably/beliefs/blob/main/docs/guide.md#worlds-identity-and-change) |
| Where do records live? | **corpus** (one collection), **world** (every admitted corpus), **epoch** (a frozen index of the world) | [Worlds, identity and change](https://github.com/verifiably/beliefs/blob/main/docs/guide.md#worlds-identity-and-change) |
| What gives records meaning? | **contracts** (base and domain), compiled into a **profile** | [Profiles](https://github.com/verifiably/beliefs/blob/main/docs/contracts.md#profiles) |
| How does anything get written? | **permits**, **writer sessions**, **operations** and their **act reports** | [Writes](https://github.com/verifiably/beliefs/blob/main/docs/writes.md) |
| How is work organised and shared? | **views** (saved queries: project, question, hypothesis), **coordination records** (task, decision, note), **publication** | [Worlds, identity and change](https://github.com/verifiably/beliefs/blob/main/docs/guide.md#worlds-identity-and-change), [Coordination contract](https://github.com/verifiably/beliefs/blob/main/docs/contracts.md#coordination-contract), [Publication](https://github.com/verifiably/beliefs/blob/main/docs/writes.md#publication) |
| How do we check the implementation? | Unit, integration and acceptance tests | [Development](https://github.com/verifiably/beliefs/blob/main/docs/development.md#gates-and-focused-runs) |

## Principles that recur

The same few rules appear on every page. Knowing them makes most decisions in
the stack predictable.

- **Derived, not stored.** Belief, a record's standing after retractions,
  whether a dataset is held, human-readable labels, and whether an operation
  finished are all computed when asked. Nothing stores a "current status" that
  could fall out of date.
- **Refuse, don't repair.** A sanctioned action either produces a valid result
  or returns a refusal naming the problem. It never guesses, downgrades, or
  quietly fixes input. A write that bypasses the sanctioned path is caught later
  by audit, which reports and changes nothing.
- **History is additive.** Records are immutable. Change is expressed by new
  records, and a tamper-evident log makes some removals detectable.
- **Structure over prose.** What a record means is carried by typed fields.
  Prose is for people and never enters identity.
- **Every computed answer names its inputs, or why it has no value.** A belief
  names its policy and a digest of the exact records it read; a `NoBelief` or a
  refusal names its reason instead; a world query names the epoch or the corpus
  states it captured. There is no implicit "latest".
- **Inert by default.** Adding a new kind of record, or a new domain vocabulary,
  cannot accidentally open a new route into belief. There is exactly one route —
  a verified assessment of a claim — and the set of routes is closed.

## Where the design is heading

The kernel today supports the path above well, and it is deliberately only part
of the goal. Three directions matter for reading the rest of the guide:

- **Weighing evidence, not just counting it.** Version 1 of the belief
  calculation gives every checked, independent assessment one vote. The
  quantities it would need to weigh them — what was estimated, on what scale,
  with what uncertainty — are already recorded as typed values. The weighting
  policy itself remains to be designed.
- **Comparing models.** A **composite** records a structure over several claims,
  such as a causal diagram, and reads each member's belief. That lets the
  evidence for one structure be set beside another's; how plausibility should be
  assigned across competing models is a direction, not yet a design.
- **Starting from observation.** Today's path begins with a stated claim and an
  analysis written for it. The intended complement begins with the data:
  characterize datasets of different types from several angles using simple,
  well-grounded methods — statistical, information-theoretic, unbiased
  detectors — with as few human or AI decisions as possible in the early steps,
  and then weigh one model or several by what is seen. This is a direction, not
  yet a design.

Finding gaps is served above the kernel: the daily surface derives a work queue
from the records, and the autonomy layer's priority function will choose what
to work on next.

## The layers of the stack

The ecosystem is called **verifiably**. It has six layers, each its own
repository. The earlier, single-repository system was called Science; here
`science` names only the daily-surface layer.

| Layer | Repository | What it does | State |
|---|---|---|---|
| Filesystem effects | [`atoms`](https://github.com/verifiably/atoms/blob/main/README.md) | Crash-safe, atomic writes to disk, with a record made before each change | Built on Linux; 0.1.0 is published on PyPI; `main`, unreleased, adds placing immutable files without a history entry and reading earlier file contents, and is certified for a newer kernel in place of the one 0.1.0 supports; crash-certified configurations are an allowlist and every other configuration fails closed; the macOS backend is not yet built |
| Storage | [`nodes`](https://github.com/verifiably/nodes/blob/main/README.md) | Generic storage of records and relations, with no scientific meaning | Built in Python and TypeScript over a shared on-disk format; the published 0.3.0 implements standard 4.0, and `main` implements standard 6.1, unreleased |
| References | [`refs`](https://github.com/verifiably/refs/blob/main/README.md) | Identifiers drawn from vocabularies, each pinned to a release, parsed and validated offline | Built in Python and TypeScript against a pinned Bioregistry release; not yet published; used by quarry, lit and science's offline gene and protein crosswalk library; in beliefs, used only by tools and tests outside the package |
| Epistemic kernel | [`beliefs`](https://github.com/verifiably/beliefs/blob/main/README.md) | Record kinds, identity, runs, verification, belief, the world index, correction, the log, and publication | One complete path built, from typed claim and held dataset through confined run and verification to a belief that counts independent assessments with equal weight, where an accepted overlap between two datasets keeps their assessments from counting as independent; worlds and epochs, additive correction, a tamper-evident log and publication built around it; not yet published |
| Daily surface | [`science`](https://github.com/verifiably/science/blob/main/README.md) | The commands people and coding agents use, over the CLI and MCP | Commands built, over the CLI and an MCP server, for acquiring data (running a retrieval plan with `science acquire` is CLI only), analysis, coordination, recording published papers, tracking which data has been seen or held back, sharing, and managing worlds; writes go through an attended writer session that `science serve` (CLI) or `science mcp serve` (MCP) launches, or through the private endpoint of a supervised run |
| Autonomy | [`autonomy`](https://github.com/verifiably/autonomy/blob/main/README.md) | Running the daily surface unattended, inside a fixed envelope | Tiers, closing check, sandbox, model egress proxy, `autonomy analyst`, `autonomy command` and `autonomy run` built; `autonomy run` supervises either a science session, through science's run endpoint, or an offline development attempt on a Git repository, which can also start under an operator-issued delegation; operator-issued allowances cap a campaign's model use, spending and analysis jobs |

The state column is a snapshot as of 2026-12-19. Each repository is the
authority for its own state: the
[atoms README](https://github.com/verifiably/atoms/blob/main/README.md),
and the linked nodes, refs, beliefs, science and autonomy READMEs.

The goal for the top two layers is a coding-agent session in
which `next` ranks a proposition, `run` executes a real analysis under
confinement, `assess` derives its assessment, `verify` checks it at
clean-environment scope, and the result is admitted to a computed belief — every
step a governed record.

## How it is built

Each layer is specified before it is built, and the care taken scales with how
much depends on it.

The kernel's public reference documents describe the current contracts. Its
[development guide](https://github.com/verifiably/beliefs/blob/main/docs/development.md)
explains the checks: unit and integration tests, cross-language parity, and
acceptance tests that drive the real engine on a certified volume. Historical
designs, conformance cuts and adoption records are archived outside the public
code repository.

The layers above have their own checks, and they are measured
by running the whole stack on a real corpus: mm30, reproduced rather than
migrated.

## Where to go next

- **The kernel:** the
  [beliefs guide](https://github.com/verifiably/beliefs/blob/main/docs/guide.md)
  explains the model and walks through a real analysis; it links to the current
  contracts and development guide.
- **The daily surface:** the
  [science README](https://github.com/verifiably/science/blob/main/README.md)
  and its guide.
- **Autonomy:** the
  [autonomy README](https://github.com/verifiably/autonomy/blob/main/README.md).
- **Terms:** the kernel's
  [glossary](https://github.com/verifiably/beliefs/blob/main/docs/glossary.md).
