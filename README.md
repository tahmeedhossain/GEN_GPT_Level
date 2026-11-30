# Nonclassicality Network

**Live pages:** https://tahmeedhossain.github.io/GEN_GPT_Level/ · **Source:** https://github.com/tahmeedhossain/GEN_GPT_Level

A curated, **signed**, typed theorem graph of quantum foundations, quantum information,
quantum thermodynamics and resource theories — built so that missing knowledge is visible:

- **Positive edges** record possibility/structure theorems (arrowheads →).
- **Negative edges** record impossibility/no-go theorems (flat-bar terminators ⊣):
  forbids, exclusions (X holds iff Y fails), failed implications, hiding relations.
- **No edge means *unsettled***, never "false" — so the open problems can be enumerated mechanically.

Eight interactive pages (open `index.html`, or the live Pages site). The current version is **v3.2** (2026-11-30):
round 6 (the notions that the audit of v3.1 found missing, sub-clusters of the state layer, and families inside each
layer), added to **v3.1** (2026-11-29, round 5, probability structure) and **v3.0** (2026-11-26), the hypergraph form
of content version v2.6 (2026-11-01). Earlier versions stay online unchanged, and `CHANGELOG.md` lists what changed
in each.

| Page | Contents |
|---|---|
| `v32.html` | **Current (v3.2, 2026-11-30), round 6: audit notions, state sub-clusters, families inside a layer.** Version 3.1 plus (A) nodes for the sixteen notions that the audit of v3.1 listed as missing: uncertainty relations, GHZ and Hardy arguments, monogamy, teleportation and dense coding, pre- and post-selection paradoxes, P-function nonclassicality, Hong–Ou–Mandel interference, indefinite causal order, Wigner's friend, self-testing, reference frames, Landauer and fluctuation theorems, the Zeno effect, geometric phases, catalysis, consistent histories; (B) eight sub-clusters of the state layer (steerable, Bell-nonlocal, pure entangled, graph, bound magic, coherent, squeezed, Fock states); (C) **families**: in every layer the recorded "special case of" edges define an order, drawn as nested frames inside the column, with the inclusions that follow by composition, a model × effect table, the inclusions that a model refutes and the candidates that survive (tab *Families*). 42 nodes, 86 binary edges (AU1–AU86) and 47 hyperedge records added; no record of v3.1 changed. 2,181 of 8,832 witness tuples charted, 0 conflicts. Note with proofs: `catalog/round6_audit_and_families.md`. |
| `v31.html` | **v3.1 (2026-11-29), round 5: probability structure (the base of v3.2).** Version 3.0 plus the three senses in which quantum statistics are called non-Bayesian: the law of total probability fails for sequences (`e-ltp`, `ax-sumrule`, witness `w-nsit`), compatible contexts have no joint distribution (`e-nojoint`, witness `w-marg`), and the update is not conditioning on one sample space (`ax-bayes`, `ax-mr`, process cluster `p-luders`); with them the Leggett–Garg effect and witness and Gleason's theorem. 11 nodes, 45 binary edges (PS1–PS45) and 19 hyperedge records added; nothing of v3.0 changed. Two extensions of the transfer calculus (state-independent records; an order on witnesses). 1,188 of 3,920 witness tuples charted, 0 conflicts. Each new record states how it was verified. Note with proofs: `catalog/round5_probability_structure.md`. |
| `v3.html` | **v3.0 (2026-11-26), hypergraph form (the base of v3.1):** network v2.6 with hyperedges. A statement that needs several nodes at once is one edge joining all of them: state + process → witness (the former pathway rows), input state + process → output state, state + process → task, several axioms → model, witness → the clusters it requires. 156 binary edges unchanged; 101 hyperedge records, each with a plain reading, conditions, scope and the v2.6 records it comes from. A transfer calculus moves verdicts along recorded cluster inclusions (981 of 3,094 witness tuples charted, 632 by records alone), checks the records against each other (0 conflicts after 7 retyped records) and lists mixed and split tuples. Forward chaining over hyperedges gives pathways. Method and proofs: `catalog/hypergraph_v3_method.md`. |
| `v26.html` | **v2.6 (2026-11-01), the binary layer of v3:** the v2.4 layered network plus round 4 — edges U1–U7 and U5b generated with the literature searched *before* each proof (156 edges); the kind of A5 corrected; scope notes on D2, R2, N1, GN5, R1, R6; SG1 closed, SG5 closed at the level of models, SG6–SG7 registered. Proofs: `catalog/network_catalog_v2.6_round4.md`. |
| `v1.html` | Flat graph (2026-10-20): 5 node types, 84 edge records (10 of them registered open problems) with verbatim statements + references; backbone of the two classicality boundaries; gaps G1–G10; propositions P1–P4. |
| `v1b.html` | **Page 1b (annotated):** identical network to v1 with a plain-language Reading + Conditions on every edge (panel and catalog); v1 unchanged. |
| `v2b.html` | **Page 2b (pathways + demo):** identical network to v2 plus plain-language readings, state→process→witness pathway overlays/tab/path-finder (combos K11 extended, K18 added), and the Round-3 before/after toggle — the same-form generation demo (141 ↔ 148 edges). v2 unchanged. |
| `v2.html` | Layered graph (v2.4, 2026-10-23, preserved): 7 layers (genesis axioms → models → state clusters → process clusters → witnesses → effects → tasks), 148 signed edges, structured witness records (requires / blind), state × process verdict matrix with uncharted-cell census, propositions N1–N2 and R1–R6, gaps SG1–SG5. |

`index.html` carries the record of the results generated by closing formerly unconnected pairs and uncharted cells:
thirteen propositions in three curation rounds (most of them compositions of known theorems or elementary arguments,
labelled as such) and round 4 (2026-11-01), run with the literature searched first, which closed seven pairs and two
registered problems with results not found in the literature and recorded two literature edges the curation had missed.

## Motivation

Three uses drove the design:

1. **Automated research-idea generation.** "No edge = unsettled" makes the open questions a
   queryable set: every gray matrix cell and every missing typed edge is a candidate theorem,
   with four closure routes (compose recorded edges, prove, counterexample, literature pass).
   The thirteen generated propositions on `index.html` were produced exactly this way.
2. **Easy reviewing.** A field review in graph form: one claim = one edge with a verbatim
   statement, references and a provenance status. Checking the review means auditing edges one
   at a time; disputing it means filing an issue against an edge id, not arguing with a
   paragraph. Releases are versioned and each records its gap census, so the review never
   silently decays.
3. **Visualization.** Layered, signed, filterable pages show the field's logical shape at a
   glance — where possibility flows, where no-go bars block — and the witness panels answer
   "what is required, at model / state / process level, to observe effect X?" interactively.

The review process is itself the generator: surveying the field in this format yields its own
research agenda as a by-product.

## Repository layout

```
index.html            landing page + generated-theorem record (GitHub Pages ready)
v1.html, v2.html      the network pages v1 and v2.4 (standalone, preserved)
v32.html              the current page (v3.2): v3.1 plus round 6 (audit notions, state sub-clusters, families)
v31.html              the page v3.1: v3.0 plus round 5 (probability structure)
v3.html               the page v3.0: hypergraph form of v2.6
v26.html              the network page v2.6 (binary edges)
v1b.html, v2b.html    presentation variants of v1 and v2.4 (plain readings, pathways, round-3 toggle)
data/network_v1.json  machine-readable v1 (nodes, edges, statements, references)
data/network_v2.json  machine-readable v2.4 (+ witness records, combos, polarity metadata)
data/network_v2.6.json machine-readable v2.6 (same schema; edges may carry an optional `condition`)
data/hypergraph_v3.json   machine-readable v3.0: v2.6 nodes and edges, hyperedges, readings, transfer results
data/hypergraph_v3.1.json machine-readable v3.1 (same schema; round-5 records carry `round` and `check`)
data/hypergraph_v3.2.json machine-readable v3.2 (same schema, plus `families`, `incidence`, `refine`, `family_stats`)
data/plain_readings.json  plain-language Reading + Conditions for every edge id (used by v1b/v2b)
catalog/              prose catalogs with full proofs (v1, v2 + Round 3, v2.6 Round 4 + scope corrections);
                      hypergraph_v3_method.md (definitions, transfer rules, proofs), hyperedges_v3.md (generated list);
                      round5_probability_structure.md (round 5: nodes, edges, proofs, reference checks),
                      hyperedges_v3.1.md (generated list);
                      round6_audit_and_families.md (round 6: nodes, edges, the family order and its proofs,
                      model x effect table, exploration, reference checks), hyperedges_v3.2.md (generated list)
tools/                build_v3.py (lift + outputs; v3.0 by default), build_v31.py (with round 5), build_v32.py (with
                      rounds 5 and 6), round5.py, round6.py (the records of the rounds), hyperclosure.py (transfer
                      engine), families.py (order inside a layer, incidence table, exploration),
                      test_hyperclosure.py (checks of the engines and of the built data),
                      check_round5.py, check_round6.py (numerical checks of the derived statements),
                      v3_template.html (page template)
CHANGELOG.md          versions and what changed
paper/                LaTeX concept paper (main.tex, refs.bib)
CITATION.cff          citation metadata (fill in author before release)
LICENSE               MIT (code/pages); cite the underlying papers for the physics
```

## Data schema (v2)

Top-level keys of `data/network_v2.json`:

- `nodes`: `{id, type ∈ {axiom, model, state, process, witness, effect, task}, label, def, s?}`
- `edges`: `{id, source, target, kind, status, statement, refs[]}`
  - `kind ∈ {implies, equiv, necessary, not_implies, enables, forbids, hides, generates, subset, pairs, excludes, hosts, witness, open}`
  - `status ∈ {theorem, partial, counterexample, derived, definition, open}` — epistemic provenance
  - polarity is **semantic** and orthogonal to status: `meta.polarity.negative_kinds` lists the no-go kinds
- `witnesses`: per-witness structured records `{requires: {model, state, process}, blind, note?, combos}`
- `combos`: referenced state × process rows with per-witness verdicts `fires / hidden / blind`
- `gaps`: named open problems and derived propositions

### Data schema (v3)

`data/hypergraph_v3.json` keeps `nodes` and `edges` of v2.6 unchanged and adds:

- `hyper`: `{id, sig, tail[], head[], mod, status, scope[], guard, reading, from[], supersedes[], refs[]}`
  - `tail` = joint premises, `head` = conclusions; a binary edge is the case of one premise and one conclusion
  - `sig ∈ {detect, unary, require, order, transform, task, logic}` (signature)
  - `mod` (modality) fixes the polarity: `fires`, `fires_all`, `can_create`, `achieves`, `jointly_*`, `requires`
    are possibility; `blind`, `hidden`, `not_always`, `cannot_create`, `cannot_achieve`, `jointly_exclude`,
    `excludes`, `forbids` are no-go
  - `scope`: tokens for standing hypotheses (`meta.hypergraph.scope_tokens`, with incompatible pairs)
  - `from`: the v2.6 / v2b records the hyperedge was lifted from; `supersedes`: binary edges it restates with
    explicit premises
- `cells`: per witness, the charted state × process tuples with class and derivations
- `closure`: census, raw-mode conflicts, transformation and task tuples, two-step pathways
- `retyped`: the v2.6 / v2b records whose form changed, with reasons

Rebuild with `python3 tools/build_v3.py`; check with `python3 tools/test_hyperclosure.py`.

**Contributing an edge:** include a precise statement, a reference (or a proof for `derived`),
a kind, a status, and respect the polarity convention. Closing an uncharted matrix cell
(gray in the v2 "Witness algebra" tab) is the canonical contribution.

## Gap census

**v3.2 (2026-11-30):** 2,181 / 8,832 state × process × witness tuples charted after transfer (1,100 by the records
alone) · 6,651 uncharted · 0 conflicts · 15 mixed and 2 split tuples · 287 binary edges + 167 hyperedge records ·
on the 3,920 tuples of v3.1 no verdict is reversed, 3 change from "fires" to "mixed" (new record K47: an entangled
state need not be steerable) and 6 become charted · families: 73 arcs, 93 derived inclusions, 55 derived exclusions,
0 clashes · model × effect table: 76 recorded and 72 derived entries, 182 of 330 cells open · 145 inclusions between
effects refuted by a model, 22 candidates of which 4 are open · new cards H6–H9, SG13–SG15; SG12 closed.

**v3.1 (2026-11-29):** 1,188 / 3,920 state × process × witness tuples charted after transfer (686 by the records
alone) · 2,732 uncharted · 0 conflicts · 6 mixed and 2 split tuples · 201 binary edges + 120 hyperedge records ·
on the 3,094 tuples of v3.0 no verdict changed · new cards H3, H4, H5, SG10, SG11, SG12.

**v3.0 (2026-11-26):** 981 / 3,094 state × process × witness tuples charted after transfer (632 by the records
alone; 182 of them are the single statement that I3 = 0 in quantum theory) · 2,113 uncharted · 0 conflicts ·
5 mixed and 2 split tuples · 156 binary edges + 101 hyperedge records · new cards H1, H2, SG8, SG9.

**v2.6 (2026-11-01):** 469 / 3,094 witness-matrix cells settled · 2,625 uncharted · 156 edges:
45 no-go · 101 possibility · 10 open · 4,049 of 4,186 node pairs unconnected · named problems
G1–G10, SG1–SG7 (SG1 closed by U1; SG5 closed at the level of models by U2).

**v2.4 (2026-10-23):** 445 / 3,094 settled · 2,649 uncharted · 148 edges: 40 no-go · 98 possibility ·
10 open · named problems G1–G10, SG1–SG5. (This README and the landing page showed 35 / 96 / 10 until
2026-11-01; those were the v2.3 counts, before the seven round-3 edges.)

## Reliability and provenance

- `theorem` edges are literature claims; post-2019 load-bearing results were verified against
  bibliographic sources during curation (Oct 2026). The paper's bibliography was verified
  programmatically against Crossref on 2026-10-23: 58/70 exact matches on volume/page/year;
  the rest are classics Crossref indexes poorly (CHSH 1969, Moyal 1949, ...), kept with their
  standard citations; two records were corrected from publisher metadata (Xu 2024; Jokinen et al. 2024).
- `derived` edges are proved in `catalog/` and in the combined paper; novelty searches for N1, R1, R3, R4
  (2026-10-23) and for U1–U7 (2026-11-01) found no prior statements. They are still not *claimed* as
  firsts; most round 1–3 results are compositions of known theorems or elementary (P1, R1, R2 are folklore-level).
- Round 4 searched the literature *before* each proof: results found there are recorded as `theorem`
  edges with the reference (U5b, U6), i.e. as corrections of the curation, not as new results.
- Scope corrections found when the proofs were written out in full (combined paper, C7–C13) are recorded
  in v2.6 as appended scope notes (D2, R2, N1, GN5, R1, R6) and as a corrected kind (A5); the released
  v2.4 file and pages keep the original records, by the versioning rule.
- Composed corollaries name the exact edges they compose, so each is auditable in one step.
- v3 (2026-11-26): the lift to hyperedges adds no physics except four marked rows (HG1, HG2, HG2b, HG3), which
  are elementary or cited. Seven records of v2.6 / v2b are retyped; two of them were found as contradictions
  by the transfer calculus, five by reading their own notes (`catalog/hyperedges_v3.md`, Section 3). The
  definitions, rules and proofs of `catalog/hypergraph_v3_method.md` are AI-generated and not yet reviewed by
  the author. Six references added there were checked against Crossref on 2026-11-26.
- v3.1 (2026-11-29): round 5 was produced by an AI assistant and is not yet reviewed by the author. Each of its 64
  records states how it was verified. Of its 45 references, one was read for the statement used (Accardi and
  Fedullo 1982), 23 were checked at the level of the abstract and 21 at the level of bibliographic data, with the
  content used from memory; the list, and the statements that rest on memory, are in
  `catalog/round5_probability_structure.md`, Sections 8 and 9. 32 records carry a proof with the record;
  `python3 tools/check_round5.py` evaluates 29 of them numerically (35 checks), the other three being algebra or
  compositions of recorded edges.
  Rebuild: `python3 tools/build_v31.py`; `python3 tools/build_v3.py` still reproduces v3.0 byte for byte.
- v3.2 (2026-11-30): round 6 was produced by an AI assistant and is not yet reviewed by the author. Each of its 133
  records states how it was verified. Of its 76 references, 47 were checked at the level of the abstract and 29 at
  the level of bibliographic data, with the content used from memory; none was read in full. The list, and the
  statements that rest on the body of a paper, are in `catalog/round6_audit_and_families.md`, Sections 13 and 14.
  43 records carry a proof with the record; `python3 tools/check_round6.py` evaluates 25 of them numerically
  (30 checks). The family order uses only edges whose statement is an inclusion; the same-layer edges that are not
  used, and why, are listed in the note and on the page. Candidates produced by the exploration are questions, not
  results. Rebuild: `python3 tools/build_v32.py`; the builds of v3.0 and v3.1 reproduce their files byte for byte.
- Corrections welcome as issues/PRs; releases record their gap census.

## Citation

See `CITATION.cff`. Please also cite the original papers carried on the edges you use;
the per-edge `refs` field is the citation of record for compiled results.
