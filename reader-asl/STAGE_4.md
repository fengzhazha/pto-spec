# PTO Reader ASL · Stage 4 delivery

**Non-normative Reader Pseudocode**

Repository baseline `a89a53d48f5708328be609fe2e6296ac8bdb4bc2`
(PTO ISA 0.59.1 release candidate). Reader input digest
`7f9b2e58e48aa9e70a2dc929aa640018a0467370f1eca93d67dcf1cfcd5e3cc3`
covers the 668 pages, source inventory, and shared registry.

## Coverage and files

A written page contains both Decode and Operation and includes its source
reconciliation. Semantic status is taken from each page header.

| Surface | Active mnemonics | Written pages | Unwritten pages | RECONCILED | DRAFT | BLOCKED |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Scalar | 473 | 473 | 0 | 473 | 0 | 0 |
| Block | 76 | 76 | 0 | 76 | 0 | 0 |
| Tile | 119 | 119 | 0 | 119 | 0 | 0 |
| **Total** | **668** | **668** | **0** | **668** | **0** | **0** |

These counts reflect the current Reader page statuses. Verified model follow-ups
and the per-instruction closure records are in the status TSV.
[Scalar and Block follow-up](SCALAR_BLOCK_CLOSURE.md),
[current status TSV](status.tsv)

- **Scalar pages** cover ALU, BRU, FSU, AGU, AMO and SYS. [Scalar](scalar)
- **Block pages** cover attributes, encoding, execution, lifecycle, and operands. [Block](block)
- **Tile pages** cover elementwise operators, predicate carriers, reductions and broadcasts, movement, rearrangement, and CUBE. [Tile](tile)
- **Per-instruction status** lists each mnemonic once with its page and independent review chapter. The source inventory retains the owning ASL and precise encoding/form IDs. [Status TSV](status.tsv), [source inventory TSV](inventory.tsv)
- **Shared vocabulary and golden samples** collect registry v0.13.0 and the current examples for each semantic family. The reference groups primitives by purpose and consolidates overloads under stable anchors. The Scalar ADD, Block B.DIM and Tile TABS Operations demonstrate direct links. [Shared primitive lookup](SHARED_PRIMITIVES.md#find-a-primitive), [golden samples and authoring conventions](GOLDEN_SAMPLES.md)

`RECONCILED` records a source-backed Reader reconciliation. `DRAFT`
records a written page with a documented source difference or
verification gap. `BLOCKED` denotes an essential meaning that cannot be
resolved from available evidence. The inventory remains pinned to the Reader baseline. Page metadata and the status TSV identify the public formal commits for
post-baseline reconciliation. Historical focused ASLRef executions are
recorded against their original revisions below; they do not establish a run
at a rewritten commit.

## Acceptance review

The Stage 3 independent evidence links every mnemonic to a chapter
crosswalk. Stage 4 rechecked the current pages and registry, including
the post-review changes recorded in Stage 3.
[Chapter evidence](STAGE_3.md#chapter-coverage),
[source reconciliation and confirmed TMOV decisions](STAGE_3.md#source-reconciliation)

| Reader question | Evidence checked across the corpus |
| --- | --- |
| Where do inputs come from? | Decode accounts for owner fields and binds locals used by Operation. Sources identify Reg5 or absolute register reads, Local/Shared Tile roles, memory, or retained block state. Form and role choices were checked in the chapter crosswalks. |
| What does it do? | Operation exposes the dataflow, arithmetic, predicate, memory transfer, or specific block update. Every page has visible dataflow or an explicit architectural effect. The full check rejects executor and contract-handler calls and direct operation-enum returns. |
| Which controls affect it? | Chapters trace form selection, defaults, type and modifier maps, scopes, masks, rounding, and layout. The static gate checks scoped carrier mappings and TEPL selectors and retains separate family-specific checks. |
| What result does it produce? | Numerical and movement chapters trace widths, signedness, exceptional values, pad and definedness. The integer and bitwise references cover representative wraps and shifts. Transfer and block examples show the concrete target or state effect. |
| Where does the result go? | Chapters trace register/discard/queue destinations, branch PC, architectural status, bundle state, GM, or Tile publication. Pair and post-index checks retain effect order. Tile examples show which path publishes each result. |

Routine Scalar Operations use local bindings and explicit expressions.
Block commands show their owned state effects and use shared helpers for
predecessor completion or the common header transition. Length in Tile
and CUBE follows observable steps such as per-coordinate traversal,
ordered accumulation, and separately controlled result publication.
The samples give the preferred expression for each pattern.
[Golden samples](GOLDEN_SAMPLES.md)

All callable names used by the fragments resolved to a registry
signature or Reader builtin. The arity scan checked 3,496 registered
calls in 1,836 fragments. The link check validated 187 stable
primitive and context anchors. The chapter reviews checked the common
semantic vocabulary against the executed paths. The checker uses
textual heuristics for public code shape and local binding. The
semantic claims, helper meaning and scope follow the cited source
evidence. [Reader checker](check_stage3.py)

## Tile follow-up review

The 60 earlier Tile DRAFT pages now match the formal source. The review
also revisited the seven premature promotions in the arithmetic chapter.
The status inventory has zero DRAFT, zero BLOCKED, and zero unknown
callable helpers.

- Atomic Local NORM TSTORE defaults omitted LB2 to physical Col=1.
  Normal Local TSTORE snapshots and writes only the requested top-left
  rectangle and retains prior stores on a first fault.
- TREM and TREMS use the same floating floor-modulo profile. Focused
  points check values, exceptional operands, and sticky status.
- The remaining follow-up aligns typed carriers and predicate bindings,
  TCVT legality and rounding, narrow floating steps, EXPDIF and ARG
  status, Shared and indexed memory, and CUBE contraction and scaling.

The exact follow-up model passed a focused ten-point ASLRef page
covering the two confirmed choices, Shared TLOAD, and CUBE arithmetic
and binding regressions. Earlier focused pages exercised the other
families during iteration. Full release validation was outside this
review. The INC/DEC high-carrier witness uses a model fixture.
The final TSTORE compatibility follow-up
`ef7fee6e8df1294a6f89dbcd16eccb243c3f86ee` passed five focused points.
The historical follow-up layout census reported unclassified helper and
layout-relation changes. The formal branch subsequently synchronized and
verified the census at `fa8ed82f61197a52969e7a0b38a7c0f32b8fbf6a`.
The Reader status does not serve as a PR or release verdict.

[Follow-up evidence](STAGE_3.md#tile-follow-up-review) · [Status TSV](status.tsv)

## Reproduce the checks

From the PTO repository root, run:

```sh
python3 reader-asl/inventory.py --check-current
python3 reader-asl/check_stage4_status.py --check
python3 reader-asl/check_stage3.py --require-review
python3 reader-asl/check_samples.py --stage-2-full --scalar-alu --scalar-chapters \
  --block-header-ranges --tile-arithmetic-conversion --tile-reduction-broadcast \
  --tile-memory --tile-cube
python3 scripts/project_asl_catalogs.py --check
```

The status checker reproduces the table from the page headers and the
12 chapter membership lists. Use `--write` to regenerate the TSV.
The current inventory check renders the current owning ASL and catalogs and
requires byte-identical inventory rows. The historical `inventory.py --check`
requires the ASL and catalog source tree to match the original baseline byte
for byte; run it at that baseline to reproduce the original check. The status
and catalog projection checks passed. The sample and ALU checks
passed all 34 Python reference cases.
[Status checker](check_stage4_status.py)
