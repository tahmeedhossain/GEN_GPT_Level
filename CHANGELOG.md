# Changelog — Nonclassicality Network (GEN_GPT_Level)

Every released version stays online unchanged; a correction is a new version alongside. Content versions
change the network; presentation variants change only how it is read.

## v3.2 — 2026-11-30 (current; `v32.html`, `data/hypergraph_v3.2.json`)

Round 6. Every record of v3.1 is kept as it was (nodes, edges, hyperedges; checked by `tools/test_hyperclosure.py`).
Note with definitions, proofs, the families, the model × effect table, the exploration and the check made on each
reference: `catalog/round6_audit_and_families.md`; generated list: `catalog/hyperedges_v3.2.md`; data:
`tools/round6.py`; engine for the families: `tools/families.py`.

- **Why.** (1) Version 3.1 listed sixteen relevant notions that were not nodes (card SG12) and left them out. A missing
  node hides every question about it; they are added. (2) Some effects are special cases of a more general effect,
  and some state clusters are families inside a more general cluster. The graph did not show this, and it was not
  known how much of it the records determine.
- **Nodes (42).** For the sixteen notions (34): axioms `ax-lf`, `ax-ssr`, `ax-landauer`, `ax-fluct`, `ax-consist`;
  states `s-pcl`, `s-pneg`; processes `p-linopt`, `p-switch`; witnesses `w-eur`, `w-mandel`, `w-causal`; effects
  `e-uncert`, `e-munc`, `e-logic`, `e-ghz`, `e-monog`, `e-pps`, `e-subpois`, `e-hom`, `e-cnonsep`, `e-cineq`, `e-friend`,
  `e-zeno`, `e-geom`, `e-ab`; tasks `t-teleport`, `t-dense`, `t-selftest`, `t-chdisc`, `t-erase`, `t-catalysis`,
  `t-embezzle`, `t-bcast`. Sub-clusters of the state layer (8): `s-steerable`, `s-bellnl`, `s-pureent`, `s-graph`,
  `s-boundmagic`, `s-cohst`, `s-squeezed`, `s-fock`.
- **Binary edges (86, AU1–AU86).** Statuses: 44 theorem, 18 derived, 14 definition, 6 counterexample, 2 partial, 2 open.
  AU59–AU61 and AU75–AU80 were found by the exploration (below).
- **Hyperedges (47).** Detection K41–K50 and K50-not; requirement arcs REQ.Mandel, REQ.CausalW, REQ.EUR; exclusions X7,
  X8; transformation T9–T13; task Q5–Q19; logic L11–L21. Two task tuples have opposite verdicts under incompatible
  hypotheses (teleportation with bound entangled states: fidelity benchmark against full data; broadcasting of
  coherence: finite against infinite reference). New scope tokens `fidelity-bench`, `fulldata-bench`, `fin-ref`,
  `inf-ref`.
- **Families inside a layer.** `tools/round6.py` lists, layer by layer, the recorded edges that state "a is a special
  case of b" (73 arcs) and the same-layer edges that do not (15, each with the reason). `tools/families.py` computes
  the order: 93 inclusions that follow by composition, 55 derived exclusions, no clash with a recorded exclusion or
  counterexample. The page draws the order as nested frames inside each column (35 frames) and gains a tab
  *Families*. Conditions are kept: an inclusion that holds in quantum theory only, or in one scope only, is drawn
  dashed, is never composed with an incompatible scope, and no derivation uses two conditions in words.
- **Model × effect table.** Models as objects, effects as attributes: 76 recorded entries, 72 derived by the two
  orders, 182 of 330 cells open, no contradiction. Read literally as inclusions, the v2.6 edges A6 and A9 would give
  12 contradictory cells; they are equivalences relative to all quasiprobability representations and all quantum
  channels and are not used as inclusions.
- **Exploration.** For every ordered pair of one layer: recorded, derived, refuted (by a model that has one effect and
  lacks the other, or by a probe on which one cluster fires and the other is blind), candidate, or without evidence.
  145 inclusions between effects are refuted by a model; 22 survive as candidates, of which 18 hold at the level of
  theories by A1, A2 and PS5 and 4 are open (card SG13). The exploration produced nine records: AU59 (the steering
  test is below the entanglement witness), AU60 (Gibbs states are not stabilizer mixtures in general), AU61, and
  AU75–AU80 (rows of separable quantum theory and of classical probability that refute two candidates).
- **Sub-clusters from the detection table.** A tuple that fires for some states of a cluster and provably not for
  others names two sub-clusters. Eight tuples have such records; the sub-clusters with a standard name are the eight
  new state nodes (card H9; SG8 partly closed).
- **Census.** 145 nodes, 287 binary edges, 167 hyperedge records. 2,181 of 8,832 witness tuples charted (1,100 by the
  records alone); 6,651 uncharted; classes: blind 1,933, hidden 7, fires on every state 139, fires 84, mixed 15, split
  2, does not always fire 1; conflicts 0. On the 3,920 tuples of v3.1 no verdict is reversed; three change from "fires"
  to "mixed" (Entangled, Basis-coherent and Discordant states with incompatible measurements on the steering test),
  because the new record K47 states that not every entangled state is steerable; 6 uncharted tuples become charted.
- **Cards.** H6–H9, SG13 (candidate inclusions), SG14 (open cells of the table), SG15 (what is still not a node);
  SG12 closed.
- **Verification.** 76 references: 47 at the level of the abstract, 29 at the level of bibliographic data with the
  content from memory; none read in full. 43 records carry a proof; 25 are evaluated numerically
  (`tools/check_round6.py`, 30 checks). `tools/test_hyperclosure.py`: 20 checks.
- **Engine.** No change to `tools/hyperclosure.py`. `tools/build_v3.py` gains the variant 3.2; its default output
  (v3.0) and the output of `tools/build_v31.py` (v3.1) are byte-identical to the released files.
- **Not done.** The concept paper (`paper/`) does not cover rounds 5 and 6. The notions listed on card SG15 are not
  nodes.

## v3.1 — 2026-11-29 (`v31.html`, `data/hypergraph_v3.1.json`)

Round 5: probability structure. Everything of v3.0 is kept as it was (nodes, edges, hyperedges and every verdict;
checked by `tools/test_hyperclosure.py`). Note with proofs, census and the check made on each reference:
`catalog/round5_probability_structure.md`; generated list: `catalog/hyperedges_v3.1.md`; data: `tools/round5.py`.

- **Why.** The network had no node for "non-Bayesian" (non-Kolmogorovian) statistics and none for the Leggett–Garg
  inequalities. The expression has three inequivalent meanings; each is now represented: (I) the law of total
  probability fails for sequences, (II) compatible contexts have no joint distribution, (III) the state update is not
  conditioning on one sample space.
- **Nodes (11).** Axioms: `ax-sumrule` (classical sum rule), `ax-bayes` (conditioning as rescaling on sub-events),
  `ax-mr` (macrorealism), `ax-gleason` (noncontextual measure on projections). Process cluster: `p-luders` (sharp
  measurements with Lüders update), containing `p-projE` and `p-pauli`. Witnesses: `w-nsit` (no-signalling in time),
  `w-marg` (marginal-problem linear program), `w-lgi` (Leggett–Garg inequalities). Effects: `e-ltp`, `e-nojoint`, `e-lg`.
- **Binary edges (45, PS1–PS45).** Sum rule and total probability (PS1–PS14), joint distributions (PS15–PS24),
  Leggett–Garg and macrorealism (PS25–PS40), update rule and Gleason (PS41–PS45). Statuses: 22 theorem, 8 derived,
  7 definition, 5 counterexample, 3 partial. Each edge records how it was verified (paper read, abstract read,
  bibliographic data only, or proof with the record).
- **Hyperedges (19).** Detection K30–K40 and K39-not; requirement arcs REQ.NSIT, REQ.LGI, REQ.Marg-LP; transformation
  T8; logic L8 (Gleason measure + conditioning on sub-events → Lüders rule), L9 (Born rule + blocking by projection →
  no third-order interference), L10 (conditioning + Boolean events → macrorealism).
- **Engine.** Two extensions, both without effect on the v3.0 records: a positive record may leave the state slot
  empty ("every state fires", K31), and witnesses may be ordered (PS22–PS25: CHSH, KCBS, state-independent KS sets
  below the marginal-problem program; Leggett–Garg below no-signalling in time), with firing moving up the order and
  blindness down. New scope tokens `meas-basis`, `sharp-luders`.
- **Derived in this round** (proofs in the note; evaluated by `tools/check_round5.py`, 35 checks): the criterion of
  Accardi and Fedullo (1982) for a Kolmogorov model of three transition probabilities is the set of three-time
  Leggett–Garg inequalities of a qubit; with general sharp measurements every state violates a Leggett–Garg
  inequality, whereas with Pauli observables qubit stabilizer states never do and some magic states do; signalling in
  time occurs in every noncontextual fragment of the network; unavoidable violations of the law of total probability
  exist exactly in non-classical theories (A1 with PS9).
- **Census.** 103 nodes, 201 binary edges, 120 hyperedge records. 1,188 of 3,920 witness tuples charted (686 by the records
  alone); 2,732 uncharted; classes: blind 1,051, hidden 7, fires on every state 59, fires 62, mixed 6, split 2, does not
  always fire 1; conflicts 0. On the 3,094 tuples of v3.0 no verdict changed and 3 uncharted tuples became charted.
- **Cards.** H3, H4, H5, SG10 (Leggett–Garg inequalities inside the noncontextual shell), SG11 (a faithful sequential
  witness of magic), SG12 (relevant notions that are still not nodes).
- **Not done.** `paper/` does not mention this round.

## v3.0 — 2026-11-26 (`v3.html`, `data/hypergraph_v3.json`)

Hypergraph form of v2.6. Nodes (92) and binary edges (156) are those of v2.6, unchanged. Method, rules and proofs:
`catalog/hypergraph_v3_method.md`; generated list: `catalog/hyperedges_v3.md`; engine: `tools/`.

- **Hyperedges (101 records, seven signatures).** Detection, state + process → witness (36): the pathway rows K1–K18
  split by modality, K19–K25 lifted from B2, B6, B7, C1, R3, U1, U6, U7, K26–K29 read off the pairings, and four rows of
  this round. Unary detection (31): the blind lists of the witness records. Requirement arcs, witness → clusters (10).
  Complements and exclusions (6). Transformation, input state + process → output state (7). Task (4). Genesis and
  logic with several premises (7). Every record carries a plain reading, conditions, scope tokens and the records it
  was lifted from.
- **Transfer calculus.** Possibility moves to larger clusters, no-go to smaller ones, and a requirement together with an
  exclusion gives blindness. 981 of 3,094 tuples charted (632 by the records alone; the v2.6 rule on the v2.6 records
  gives 469); 2,113 uncharted; classes: blind 914, hidden 7, fires on every state 19, fires 33, mixed 5, split 2,
  does not always fire 1; conflicts 0.
- **Retyped records (7).** Found as contradictions by the calculus: K16 (against K14 with S10), "MagicW blind on
  Clifford operations" (against K10). Found by reading the note: "Parity blind on Gaussian operations", "CohW blind on
  incoherent operations", "KCBS blind on stabilizer states", K10 (Parity) and K11 (CHSH), the last two from a universal
  to an existential no-go. The pages v2, v2b and v2.6 keep the original records.
- **Rows of this round.** HG1 (a stabilizer state violates KCBS with non-stabilizer rays), HG2 / HG2b (incoherent
  operations can read coherence out; dephasing-covariant ones cannot), HG3 (homodyne tomography detects Wigner
  negativity; Lvovsky et al. 2001).
- **Page.** Same layered form as v2.6; hyperedges drawn as dots with one spoke per premise; a layer toggle returns
  the v2.6 drawing; hyperedge catalog; forward chaining over hyperedges; witness matrix with derivations.
- **Cards.** H1, H2, SG8 (clusters to refine, read off the mixed and split tuples), SG9 (uncharted tuples after transfer).

## v2.6 — 2026-11-01 (`v26.html`, `data/network_v2.6.json`)

Round 4, run for the combined paper *The Great Epistemic Network* with the literature searched **before**
each proof (proofs: `catalog/network_catalog_v2.6_round4.md`).

- New edges (8): **U1** `p-cov → e-ctx` (implies, derived; the covariant/TTS fragment is noncontextual iff H is
  nondegenerate; closes SG1), **U2** `p-filter → e-ctx` (not_implies, derived; contextuality with all measurements
  is invariant under invertible filters; closes SG5 at the level of models), **U3** `m-stab-odd → e-steer`
  (implies, derived), **U4** `s-tts → s-magic` (forbids, derived), **U5** `p-cov → s-magic` (hides, derived),
  **U5b** `p-thermalops → s-magic` (implies, theorem: de Oliveira Junior et al., arXiv:2511.13839),
  **U6** `s-zerodisc → e-ctx` (forbids, theorem: Plávala–Gühne Thm. 2, with a direct proof),
  **U7** `s-discord → e-ctx` (not_implies, counterexample).
- Corrected kind: **A5** `excludes` → `forbids` (contextual ⇒ not simplicial; the biconditional is refuted by the toy theory).
- Appended scope notes: **D2**, **R2**, **N1** (tomographically complete convention; N1 converse = U1), **GN5** (necessity only),
  **R1** (coherence and entanglement, not discord, are confined to degeneracy blocks), **R6** (Sorkin's setting; SG4 = binary toy theory),
  **A7** (status note: composed corollary), **P7** (reference: Hirsch et al. 2013).
- Witness records: `w-magicw` blind on `s-tts` and `p-cov` (H nondegenerate with a stabilizer eigenbasis; U4, U5);
  `w-ncineq` blindness note on `p-cov` extended to the degenerate case (U1).
- Gaps: SG1 closed; SG5 closed at the level of models; P4 note (DV instance U3); SG4 scope; new **SG6**, **SG7**.
- Census: 156 edges (101 possibility, 45 no-go, 10 open); 469 / 3,094 witness-matrix cells settled; 4,049 of 4,186 node pairs unconnected.
- Landing page and README: the stale polarity census 35 / 96 / 10 (the v2.3 counts) corrected to 40 / 98 / 10 for v2.4;
  v1 described as 84 edge records (10 of them open problems) instead of "81 edges".

## 2.5 — 2026-10-23 (citation-file release; `v1b.html`, `v2b.html`)

Presentation variants of v1 and v2.4: plain-language readings with conditions on every edge
(`data/plain_readings.json`); on v2b, state → process → witness pathway overlays, a path finder, the pathway rows
K11 and K18, and the round-3 before/after toggle (141 ↔ 148 edges). Networks unchanged.

## v2.4 — 2026-10-23 (`v2.html`, `data/network_v2.json`)

Round 3: edges R1–R6 (seven records, R4 in two parts) generated from uncharted cells; gaps SG4–SG5. 148 edges; 445 / 3,094 cells settled.

## v2.2–2.3 — 2026-10-21

Signed semantics: the exclusion kind (X ⇔ ¬Y) and the hosting kind; impossibility edges drawn with flat-bar terminators
and polarity filters; machine-readable polarity metadata. 141 edges.

## v2.0 — 2026-10-21

Layered form: seven node types (genesis axioms, models, state clusters, process clusters, witnesses, effects, tasks);
structured witness records; the state × process verdict matrix; N1, N2; genesis edges; gaps SG1–SG3.

## v1 — 2026-10-20 (`v1.html`, `data/network_v1.json`)

Flat graph: five node types, 84 edge records (10 of them registered open problems occupying an edge), propositions
P1–P4, gaps G1–G10.
