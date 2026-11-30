#!/usr/bin/env python3
"""round5.py - the records added in round 5 (version 3.1): probability structure.

Theme: the three inequivalent senses in which quantum statistics are called "non-Bayesian" or
"non-Kolmogorovian", with the Leggett-Garg family, the Lueders rule and Gleason's theorem:

  I    the law of total probability fails for sequences          (ax-sumrule, e-ltp, w-nsit)
  II   compatible contexts have no joint distribution            (e-nojoint, w-marg)
  III  the state update is not conditioning on one sample space  (ax-bayes, ax-mr, p-luders)

This module only holds data.  tools/build_v3.py reads it when GEN_VARIANT=3.1 (see tools/build_v31.py).
Version 3.0 is not affected: every record of v3.0 is kept as it is, and the v3.0 files are rebuilt
byte-identically by `python3 tools/build_v3.py`.

Verification levels of the references (REFS): "text" = the paper was read for the statement used,
"abstract" = the abstract was read, "bib" = bibliographic data checked against Crossref and the
content used from memory.  Statements marked "derived" carry their proof and are evaluated
numerically in tools/check_round5.py.
"""

ROUND = 5
DATE = "2026-11-29"

# ----------------------------------------------------------------------------- references
REFS = {
    "feynman": ("Feynman, Rev. Mod. Phys. 20, 367 (1948)", "bib"),
    "sorkin": ("Sorkin, Mod. Phys. Lett. A 9, 3119 (1994)", "abstract"),
    "griffiths": ("Griffiths, J. Stat. Phys. 36, 219 (1984)", "bib"),
    "accardi": ("Accardi, Fedullo, Lett. Nuovo Cimento 34, 161 (1982)", "text"),
    "ballentine": ("Ballentine, Am. J. Phys. 54, 883 (1986)", "abstract"),
    "fs": ("Fuchs, Schack, Rev. Mod. Phys. 85, 1693 (2013)", "abstract"),
    "fine": ("Fine, PRL 48, 291 (1982)", "bib"),
    "pitowsky": ("Pitowsky, Brit. J. Philos. Sci. 45, 95 (1994)", "bib"),
    "ab": ("Abramsky, Brandenburger, NJP 13, 113036 (2011)", "abstract"),
    "vorobev": ("Vorob'ev, Theory Probab. Appl. 7, 147 (1962)", "bib"),
    "klyachko": ("Klyachko, Can, Binicioglu, Shumovsky, PRL 101, 020403 (2008)", "bib"),
    "cabello": ("Cabello, PRL 101, 210401 (2008)", "bib"),
    "yuoh": ("Yu, Oh, PRL 108, 030402 (2012)", "bib"),
    "spekkens05": ("Spekkens, PRA 71, 052108 (2005)", "abstract"),
    "ks15": ("Kunjwal, Spekkens, PRL 115, 110403 (2015)", "abstract"),
    "lg": ("Leggett, Garg, PRL 54, 857 (1985)", "bib"),
    "eln": ("Emary, Lambert, Nori, Rep. Prog. Phys. 77, 016001 (2014)", "bib"),
    "kb": ("Kofler, Brukner, PRA 87, 052115 (2013)", "abstract"),
    "ck15": ("Clemente, Kofler, PRA 91, 062103 (2015)", "abstract"),
    "ck16": ("Clemente, Kofler, PRL 116, 150401 (2016)", "abstract"),
    "hall16": ("Halliwell, PRA 93, 022123 (2016)", "abstract"),
    "hall17": ("Halliwell, PRA 96, 012121 (2017)", "abstract"),
    "budroni": ("Budroni, Moroder, Kleinmann, Guhne, PRL 111, 020403 (2013)", "abstract"),
    "fritz": ("Fritz, NJP 12, 083055 (2010)", "abstract"),
    "wm": ("Wilde, Mizel, Found. Phys. 42, 256 (2012)", "abstract"),
    "mt": ("Maroney, Timpson, arXiv:1412.6139 (2014)", "abstract"),
    "mark": ("Markiewicz et al., PRA 89, 042109 (2014)", "abstract"),
    "schmid": ("Schmid, Quantum 8, 1217 (2024)", "abstract"),
    "wj": ("Williams, Jordan, PRL 100, 026804 (2008)", "abstract"),
    "pl": ("Palacios-Laloy, Mallet, Nguyen, Bertet, Vion, Esteve, Korotkov, Nat. Phys. 6, 442 (2010)", "bib"),
    "rkm": ("Ruskov, Korotkov, Mizel, PRL 96, 200404 (2006)", "bib"),
    "li": ("Li, Lambert, Chen, Chen, Nori, Sci. Rep. 2, 885 (2012)", "abstract"),
    "se": ("Schild, Emary, PRA 92, 032101 (2015)", "abstract"),
    "hw": ("Heinosaari, Wolf, J. Math. Phys. 51, 092201 (2010)", "abstract"),
    "plavala": ("Plavala, PRA 94, 042108 (2016)", "bib"),
    "spekkens07": ("Spekkens, PRA 75, 032110 (2007)", "bib"),
    "brs": ("Bartlett, Rudolph, Spekkens, PRA 86, 012103 (2012)", "bib"),
    "catani": ("Catani, Leifer, Schmid, Spekkens, Quantum 7, 1119 (2023)", "bib"),
    "bub": ("Bub, J. Philos. Logic 6, 381 (1977)", "bib"),
    "cz": ("Cassinelli, Zanghi, Nuovo Cimento B 73, 237 (1983)", "bib"),
    "ls": ("Leifer, Spekkens, PRA 88, 052130 (2013)", "abstract"),
    "pb": ("Parzygnat, Buscemi, Quantum 7, 1013 (2023)", "abstract"),
    "gleason": ("Gleason, J. Math. Mech. 6, 885 (1957)", "bib"),
    "bell66": ("Bell, Rev. Mod. Phys. 38, 447 (1966)", "bib"),
    "busch": ("Busch, PRL 91, 120403 (2003)", "bib"),
}
LEVEL_WORD = {"text": "paper read", "abstract": "abstract read", "bib": "bibliographic data checked, content from memory"}
SHORT = {
    "feynman": "Feynman 1948", "sorkin": "Sorkin 1994", "griffiths": "Griffiths 1984", "accardi": "Accardi, Fedullo 1982",
    "ballentine": "Ballentine 1986", "fs": "Fuchs, Schack 2013", "fine": "Fine 1982", "pitowsky": "Pitowsky 1994",
    "ab": "Abramsky, Brandenburger 2011", "vorobev": "Vorob'ev 1962", "klyachko": "Klyachko et al. 2008", "cabello": "Cabello 2008",
    "yuoh": "Yu, Oh 2012", "spekkens05": "Spekkens 2005", "ks15": "Kunjwal, Spekkens 2015", "lg": "Leggett, Garg 1985",
    "eln": "Emary, Lambert, Nori 2014", "kb": "Kofler, Brukner 2013", "ck15": "Clemente, Kofler 2015", "ck16": "Clemente, Kofler 2016",
    "hall16": "Halliwell 2016", "hall17": "Halliwell 2017", "budroni": "Budroni et al. 2013", "fritz": "Fritz 2010",
    "wm": "Wilde, Mizel 2012", "mt": "Maroney, Timpson 2014", "mark": "Markiewicz et al. 2014", "schmid": "Schmid 2024",
    "wj": "Williams, Jordan 2008", "pl": "Palacios-Laloy et al. 2010", "rkm": "Ruskov, Korotkov, Mizel 2006", "li": "Li et al. 2012",
    "se": "Schild, Emary 2015", "hw": "Heinosaari, Wolf 2010", "plavala": "Plavala 2016", "spekkens07": "Spekkens 2007",
    "brs": "Bartlett, Rudolph, Spekkens 2012", "catani": "Catani et al. 2023", "bub": "Bub 1977",
    "cz": "Cassinelli, Zanghi 1983", "ls": "Leifer, Spekkens 2013", "pb": "Parzygnat, Buscemi 2023", "gleason": "Gleason 1957",
    "bell66": "Bell 1966", "busch": "Busch 2003",
}
assert set(SHORT) == set(REFS)


def cite(*keys):
    return [REFS[k][0] for k in keys]


NO_NUMERIC = {"PS2", "PS5", "L10"}      # proofs by algebra or by composition of recorded edges only


def check_of(status, keys, proof=False, note="", id=""):
    """Verification line stored with a record."""
    parts = []
    if status == "definition":
        parts.append("Definition")
    if proof or status == "derived":
        parts.append("Proof with the record" + ("" if id in NO_NUMERIC else ", evaluated numerically in tools/check_round5.py"))
    for lvl in ("text", "abstract", "bib"):
        ks = [k for k in keys if REFS[k][1] == lvl]
        if ks:
            parts.append(LEVEL_WORD[lvl].capitalize() + ": " + "; ".join(SHORT[k] for k in ks))
    if note:
        parts.append(note)
    return ". ".join(parts) + ("." if parts else "")


# ----------------------------------------------------------------------------- scope tokens
SCOPE_TOKENS = {
    "meas-basis": "coherence taken with respect to the eigenprojectors of the first measurement of the sequence",
    "sharp-luders": "every measurement of the sequence is sharp and implemented by its own Lueders instrument, the least invasive one",
}

# ----------------------------------------------------------------------------- nodes
NODES = [
    {"id": "ax-sumrule", "type": "axiom", "label": "Classical sum rule (law of total probability)",
     "def": "For the exclusive alternatives a of an intermediate quantity, p(b) = sum_a p(a) p(b|a): later statistics are the same whether or not the intermediate quantity is measured and left unread. In Sorkin's hierarchy this is the second-order sum rule I2 = 0, with blocking of alternatives represented by the selective measurement."},
    {"id": "ax-bayes", "type": "axiom", "label": "Bayesian conditioning (rescaling on sub-events)",
     "def": "On learning an event A, the probability of every event B contained in A becomes p(B)/p(A). On a Boolean event algebra this fixes p(B|A) = p(A and B)/p(A) for all B; on the projections of a Hilbert space it fixes the Lüders rule (Bub)."},
    {"id": "ax-mr", "type": "axiom", "label": "Macrorealism (one sample space, noninvasive measurement)",
     "def": "Leggett and Garg: a system with distinct available states is at each time in one of them (macrorealism per se), and which one can be determined with arbitrarily small effect on the later dynamics (noninvasive measurability). Operationally: all measured quantities are random variables on one sample space and registering an outcome only conditions. In GPT terms: the system is described by a simplex (Schmid)."},
    {"id": "ax-gleason", "type": "axiom", "label": "Noncontextual probability measure on projections (Gleason)",
     "def": "Each projection of a Hilbert space gets a probability that does not depend on the measurement it is part of, additive over orthogonal projections. In dimension at least 3 every such assignment is the Born rule p(P) = Tr(W P) with a density operator W (Gleason); in every dimension the same follows when additivity is required on all effects (Busch)."},
    {"id": "p-luders", "type": "process", "s": "Lüders", "label": "Sharp measurements with Lüders update",
     "def": "Sequences of projective measurements. A registered outcome a updates rho to P_a rho P_a / p(a); an outcome that is not read updates rho to sum_a P_a rho P_a. The least invasive implementation of a sharp measurement, assumed in Leggett-Garg and no-signalling-in-time tests."},
    {"id": "w-nsit", "type": "witness", "s": "NSIT", "label": "No-signalling-in-time conditions",
     "def": "delta(b) = p(b) - sum_a p(a, b): the statistics of a later measurement with and without an earlier measurement that is not read; at two times, and at three times as NSIT(1)23 and NSIT 1(2)3. All conditions hold iff the sequential statistics are the marginals of one joint distribution (Clemente, Kofler). For a sharp first measurement with Lüders update delta(b) = Tr[P_b (rho - sum_a P_a rho P_a)], the 'quantum witness' of Li et al."},
    {"id": "w-marg", "type": "witness", "s": "Marg-LP", "label": "Marginal-problem linear program",
     "def": "Given the outcome distributions of several contexts (sets of compatible measurements performed together) on one preparation: the linear program that decides whether one distribution over the outcomes of all measurements has every context distribution as a marginal. Bell, KCBS and state-independent KS inequalities are its facets for particular scenarios."},
    {"id": "w-lgi", "type": "witness", "s": "LGI", "label": "Leggett-Garg inequalities",
     "def": "For a two-valued quantity measured at three times, each pair in a separate run: 1 + s C12 + s' C23 + s s' C13 >= 0 for s, s' = +1, -1; one of the four is K3 = C12 + C23 - C13 <= 1. Sharp qubit measurements with Lüders update reach K3 = 3/2."},
    {"id": "e-ltp", "type": "effect", "label": "Violation of the law of total probability (signalling in time)",
     "def": "p(b) differs from sum_a p(a) p(b|a): an earlier measurement that is performed and not read changes later statistics. 'Non-Kolmogorovian' or 'non-Bayesian' statistics in the sense of Feynman and Accardi. As a nonclassicality notion it is taken over all implementations of the earlier measurement, because a clumsy measurement produces it in a classical theory too."},
    {"id": "e-nojoint", "type": "effect", "label": "No joint distribution for compatible contexts",
     "def": "Context distributions that agree on shared measurements and are not the marginals of any one distribution over the outcomes of all measurements: no Kolmogorov model with context-independent random variables, no global section (Abramsky, Brandenburger). In a Bell scenario this is the absence of a local hidden-variable model (Fine)."},
    {"id": "e-lg", "type": "effect", "label": "Leggett-Garg inequality violation",
     "def": "Two-time correlators of one two-valued quantity, measured pairwise in separate runs, that are not the pair correlators of any joint distribution over the three times."},
]

# ----------------------------------------------------------------------------- binary edges
E = []          # (id, source, target, kind, status, statement, ref keys, reading, conditions, proof flag)


def edge(id, source, target, kind, status, statement, refs, reading, cond, proof=False):
    E.append({"id": id, "source": source, "target": target, "kind": kind, "status": status, "statement": statement,
              "refs": cite(*refs), "check": check_of(status, refs, proof, id=id), "round": ROUND, "_r": reading, "_c": cond})


# --- I. sum rule and the law of total probability ------------------------------------------------
edge("PS1", "ax-sumrule", "e-interf2", "forbids", "definition",
     "Sorkin's second-order term I2(A, B) = P(A or B) - P(A) - P(B), for exclusive alternatives A and B, is by definition the deviation from the classical sum rule; two-path interference is its non-vanishing. Griffiths' consistency conditions are the conditions under which the sum rule holds for a family of histories.",
     ["sorkin", "griffiths"],
     "Where the classical sum rule holds there is no two-path interference: the interference term is defined as the deviation from that rule.",
     "Blocking of alternatives represented by the selective measurement.")
edge("PS2", "ax-sumrule", "ax-sorkin", "implies", "theorem",
     "Each sum rule of Sorkin's hierarchy implies its successor. If I2 = 0 for all pairs of exclusive alternatives, then P(123) = P(1) + P(2) + P(3) and P(ij) = P(i) + P(j), hence I3 = P(123) - P(12) - P(13) - P(23) + P(1) + P(2) + P(3) = 0. The converse fails: quantum theory has I3 = 0 and I2 different from 0.",
     ["sorkin"],
     "The classical sum rule implies the absence of third-order interference; the converse fails, and quantum theory is the standard example.",
     "Sorkin's setting: exclusive alternatives of one system.", proof=True)
edge("PS3", "ax-sumrule", "e-ltp", "excludes", "definition",
     "The sum rule holds for a sequence of measurements exactly when no violation of the law of total probability occurs in it: delta(b) = p(b) - sum_a p(a, b) = 0 for every b and every state.",
     [],
     "The classical sum rule and a violation of the law of total probability are each other's negation.",
     "For a given sequence of measurements with a given implementation.")
edge("PS4", "e-ltp", "e-interf2", "equiv", "derived",
     "For sharp alternatives with projectors P_a, blocking by projection and Lüders update: delta(b) = p(b) - sum_a Tr(P_b P_a rho P_a) = sum over pairs a < a' of I2(a, a'; b), with I2(a, a'; b) = 2 Re Tr(P_b P_a rho P_a'). A violation of the law of total probability is second-order interference between the alternatives of the first measurement, and conversely a nonzero I2 for two alternatives gives a violation for the measurement that separates them. Feynman states the failure of the classical composition law for exactly this reason; Halliwell notes that the no-signalling-in-time conditions hold only for zero interference.",
     ["feynman", "sorkin", "hall17"],
     "For sharp measurements, a violation of the law of total probability is the same thing as two-path interference between the alternatives of the earlier measurement.",
     "Quantum theory; sharp first measurement; blocking represented by projection; Lüders update.")
edge("PS5", "e-ltp", "m-classical", "excludes", "derived",
     "Unavoidable violations of the law of total probability exist iff the theory is not classical. If the state space is a simplex, every measurement has the conditioning instrument, which changes no later statistics. If it is not, there is an incompatible pair of measurements (A1), and for an incompatible pair every instrument of the first changes the statistics of the second for some state (PS9). Hypotheses as in A1: finite dimension, all mathematically allowed effects available.",
     ["plavala", "hw"],
     "A theory is classical exactly when every measurement can be implemented so that, left unread, it changes nothing later.",
     "Finite-dimensional GPT with all effects allowed (as in A1). 'Unavoidable' = for every implementation of the earlier measurement.")
edge("PS6", "m-quantum", "ax-sumrule", "forbids", "theorem",
     "Quantum probabilities for sequences do not obey the classical composition law P_ac = sum_b P_ab P_bc; amplitudes compose instead, and the classical law holds again when the intermediate quantity is measured (Feynman 1948, Sec. 2). With a SIC reference measurement the Born rule reads q(j) = sum_i [(d+1) p(i) - 1/d] r(j|i) in place of the law of total probability (Fuchs, Schack). For three two-valued observables with transition probabilities p, q, r a Kolmogorov model exists iff |p + q - 1| <= r <= 1 - |p - q|, a complex Hilbert space model iff -1 <= (p + q + r - 1)/(2 sqrt(pqr)) <= 1 (Accardi, Fedullo, Theorems 2 and 7); quantum transition probabilities violate the first condition. The formalism of quantum theory satisfies the axioms of probability theory once each probability is referred to its own experimental arrangement (Ballentine): what fails is the identification of probabilities across arrangements.",
     ["feynman", "accardi", "fs", "ballentine"],
     "Quantum theory violates the classical sum rule: probabilities of a sequence are not obtained by summing over the unobserved intermediate alternatives.",
     "No measurement of the intermediate quantity. Ballentine's point stands: no axiom of probability theory is violated within one experimental arrangement. The formula of Fuchs and Schack and Section 2 of Feynman are quoted from memory.")
edge("PS7", "m-spekkens", "ax-sumrule", "forbids", "derived",
     "Toy bit with ontic states 1..4 and the measurements {1,2}|{3,4} and {1,3}|{2,4}. Epistemic state {1,3}: the second measurement gives {1,3} with probability 1. If the first measurement is made before it and not read, the ontic state is re-randomised inside the cell found, and the second gives {1,3} with probability 1/2. Defect delta = 1/2.",
     ["spekkens07"],
     "The toy theory violates the sum rule for sequences: an unread measurement changes later statistics, because measuring re-randomises the ontic state.",
     "Single toy bit with the update rule of the toy theory.")
edge("PS8", "s-coh", "e-ltp", "necessary", "derived",
     "Two-time condition, sharp first measurement, Lüders update: delta(b) = Tr[P_b (rho - sum_a P_a rho P_a)], which vanishes for every later measurement iff rho commutes with every P_a. Coherence with respect to the first measurement is necessary and sufficient. The quantity is the 'quantum witness' of Li et al.; its maximal violations are bounded by Schild and Emary. In the three-time conditions the first, selective measurement prepares the coherence, and no property of the initial state is needed (K31).",
     ["li", "se", "kb"],
     "At two times, a state shows a violation of the law of total probability exactly when it is coherent with respect to the earlier measurement.",
     "Two-time condition; sharp first measurement; Lüders update. Not needed at three times.")
edge("PS9", "e-incomp", "e-ltp", "implies", "theorem",
     "If an instrument {I_a} of the measurement A leaves the statistics of B unchanged for every state, sum_a I_a*(B_b) = B_b, then G(a, b) = I_a*(B_b) is positive, sums to the identity and has the marginals sum_b G(a, b) = A_a and sum_a G(a, b) = B_b: a joint measurement. Hence for an incompatible pair every implementation of the first measurement changes the statistics of the second for some state. For sharp measurements the converse holds (the Lüders instrument does not disturb iff the measurements commute); in general non-disturbance, joint measurability and commutativity are different notions (Heinosaari, Wolf).",
     ["hw"],
     "Incompatible measurements cannot be performed in sequence without the first changing the statistics of the second: incompatibility implies signalling in time, whatever the implementation.",
     "Any GPT in which an instrument followed by an effect is an effect. For some state.", proof=True)
edge("PS10", "e-ltp", "e-ctx", "not_implies", "counterexample",
     "Signalling in time does not imply contextuality: the toy theory, Gaussian quantum mechanics and the odd-dimensional stabilizer subtheory are noncontextual, and each contains measurements that disturb one another (toy bit: PS7; a Gaussian position measurement broadens momentum: K36; Pauli Z then Pauli X on a stabilizer state: K37).",
     ["spekkens07", "brs", "catani"],
     "A violation of the law of total probability is not a proof of contextuality: noncontextual theories with measurement disturbance show it.",
     "Epistricted theories; least invasive instruments available in each.")
edge("PS11", "e-ltp", "e-nojoint", "not_implies", "counterexample",
     "In the toy theory every measurement outcome is a function of the ontic state, so all measurements on one preparation have a joint distribution; sequences still violate the law of total probability, because the measurement re-randomises the ontic state (PS7).",
     ["spekkens07"],
     "Signalling in time does not mean that the measurements lack a joint distribution: in the toy theory all outcomes are fixed by the ontic state, and sequences still disturb.",
     "Toy theory. The two notions refer to different arrangements: sequences against jointly performed contexts.")
edge("PS12", "e-kd", "e-ltp", "implies", "derived",
     "If the Kirkwood-Dirac distribution Q(a, b) = Tr(P_b P_a rho) has a negative or non-real entry, rho does not commute with every P_a (otherwise Q(a, b) = Tr(P_b P_a rho P_a) >= 0), and then the two-time condition is violated for the first measurement {P_a} and a suitable later measurement (PS8).",
     ["kb"],
     "Kirkwood-Dirac nonpositivity implies a violation of the law of total probability for the same first measurement and a suitable second one.",
     "Two-basis Kirkwood-Dirac distribution; sharp measurements; Lüders update. The second measurement may have to be changed.")
edge("PS13", "e-ltp", "e-kd", "not_implies", "counterexample",
     "For a fixed pair of measurements a violation does not need Kirkwood-Dirac nonpositivity: the state |+> with first basis Z and second basis X has Q = (1/2, 0; 1/2, 0), a probability distribution, and delta(+) = 1/2. With the second basis free the two notions coincide: both are equivalent to coherence with respect to the first basis.",
     [],
     "For a fixed pair of measurements the law of total probability can fail while the Kirkwood-Dirac distribution is an ordinary probability distribution.",
     "Fixed pair of bases. Example: |+>, Z then X.", proof=True)
edge("PS14", "w-nsit", "e-ltp", "pairs", "definition",
     "The no-signalling-in-time conditions test the law of total probability for a sequence. A suitable set of them, together with the arrow of time, is necessary and sufficient for the sequential statistics to be the marginals of one joint distribution (Clemente, Kofler). A violation certifies that the earlier measurement changed the state; it certifies nonclassicality only if that measurement was implemented as gently as the theory allows (clumsiness loophole).",
     ["kb", "ck15", "li", "wm"],
     "The no-signalling-in-time conditions detect violations of the law of total probability.",
     "The verdict depends on how the earlier measurement is implemented.")

# --- II. joint distributions -----------------------------------------------------------------------
edge("PS15", "e-bell", "e-nojoint", "implies", "theorem",
     "In a Bell scenario a local hidden-variable model exists iff the observed pair distributions are the marginals of one joint distribution of all the observables (Fine). The Bell inequalities are the facets of the corresponding correlation polytope (Pitowsky). Within a Bell scenario the implication is an equivalence.",
     ["fine", "pitowsky"],
     "A Bell-inequality violation means that the measured pair distributions have no common joint distribution.",
     "Bell scenario: compatible measurements on separate wings.")
edge("PS16", "e-ksdep", "e-nojoint", "implies", "theorem",
     "A joint distribution over the outcomes of all measurements of a KS-type scenario satisfies every noncontextuality inequality of the scenario, so a violated inequality (KCBS for the five-cycle) excludes it: the context distributions have no global section (Abramsky, Brandenburger).",
     ["klyachko", "ab"],
     "A violated Kochen-Specker-type inequality means that the context distributions have no common joint distribution.",
     "Sharp, compatible measurements within each context.")
edge("PS17", "e-ks", "e-nojoint", "implies", "theorem",
     "In a state-independent proof every noncontextual assignment of values to the observables satisfies an inequality that every quantum state violates (Cabello; Yu, Oh). A joint distribution reproducing the context statistics is a mixture of such assignments, so there is none for any state. For sets with a Kochen-Specker colouring obstruction no assignment exists at all.",
     ["cabello", "yuoh", "ab"],
     "A state-independent Kochen-Specker set has no joint distribution for its context statistics, whatever the state.",
     "Dimension at least 3.")
edge("PS18", "e-incomp", "e-nojoint", "necessary", "theorem",
     "If all measurements of a scenario are jointly measurable, the outcome distribution of the parent measurement is a joint distribution: incompatibility is necessary. It is not sufficient: the contexts must form a cyclic structure (for an acyclic one every consistent family of context distributions has a joint distribution, Vorob'ev), and state-dependent scenarios need suitable states.",
     ["fine", "vorobev"],
     "Without incompatible measurements every family of contexts has a joint distribution.",
     "Any theory. Not sufficient.")
edge("PS19", "m-classical", "e-nojoint", "forbids", "theorem",
     "In a simplex theory all measurements are jointly measurable (A1), so every family of contexts has a joint distribution (PS18).",
     ["plavala"],
     "In a classical theory compatible contexts always have a joint distribution.",
     "Simplex state space.")
edge("PS20", "e-nojoint", "e-ctx", "implies", "theorem",
     "For sharp quantum measurements, failure of a joint distribution is failure of Kochen-Specker noncontextuality, which is measurement noncontextuality together with outcome determinism. Outcome determinism for sharp measurements follows from preparation noncontextuality (Spekkens 2005), so no generalized-noncontextual model exists. Without sharpness, inequalities that do not assume determinism are needed (Kunjwal, Spekkens).",
     ["spekkens05", "ks15"],
     "For sharp quantum measurements, the absence of a joint distribution implies generalized contextuality.",
     "Quantum theory; sharp measurements. The step from preparation noncontextuality to outcome determinism is in the body of Spekkens (2005), used here from memory.")
edge("PS21", "w-marg", "e-nojoint", "pairs", "definition",
     "The linear program is infeasible exactly when the context distributions have no joint distribution. If negative weights are allowed, a solution exists exactly for no-signalling (no-disturbance) families (Abramsky, Brandenburger): the effect is the impossibility of a nonnegative solution.",
     ["ab", "fine", "pitowsky"],
     "The marginal-problem linear program detects the absence of a joint distribution.",
     "Context distributions that agree on shared measurements.")
edge("PS22", "w-bell", "w-marg", "subset", "theorem",
     "Every Bell inequality holds for every joint distribution of all the observables of the scenario; for two parties with two two-outcome measurements each the CHSH inequalities are also sufficient (Fine). Where a Bell inequality is violated, the linear program is infeasible for the same data.",
     ["fine", "pitowsky"],
     "Whenever a Bell inequality is violated, the marginal-problem program is infeasible for the same data.",
     "Same data.")
edge("PS23", "w-kcbs", "w-marg", "subset", "theorem",
     "The KCBS inequality holds for every joint distribution over the five two-valued measurements of the pentagon: where it is violated, the linear program is infeasible for the same data.",
     ["klyachko", "ab"],
     "Whenever the KCBS inequality is violated, the marginal-problem program is infeasible for the same data.",
     "Same data.")
edge("PS24", "w-sic", "w-marg", "subset", "theorem",
     "A state-independent KS inequality holds for every joint distribution over the measurements of the set: where it is violated, the linear program is infeasible for the same data.",
     ["cabello", "yuoh", "ab"],
     "Whenever a state-independent Kochen-Specker inequality is violated, the marginal-problem program is infeasible for the same data.",
     "Same data.")

# --- III. Leggett-Garg and macrorealism ------------------------------------------------------------
edge("PS25", "w-lgi", "w-nsit", "subset", "theorem",
     "Let p_ij be the pair distributions of the three runs with two measurements and p_123 the distribution of the run with all three. p_12 is a marginal of p_123 because the third measurement comes later. If NSIT 1(2)3 and NSIT (1)23 hold, p_13 and p_23 are marginals of p_123 as well, so the three correlators come from one joint distribution and every Leggett-Garg inequality holds. Where an inequality is violated, one of the two conditions fails for the same sequence. Halliwell: the no-signalling-in-time conditions do not require, and imply, the Leggett-Garg inequalities.",
     ["ck15", "hall17"],
     "Whenever a Leggett-Garg inequality is violated, a no-signalling-in-time condition is violated for the same measurements.",
     "Same three measurements; the test needs the additional run in which all three are made.", proof=True)
edge("PS26", "ax-mr", "e-lg", "forbids", "theorem",
     "Under macrorealism the three two-time correlators are pair correlators of one joint distribution, so 1 + s C12 + s' C23 + s s' C13 >= 0 (Leggett, Garg). For a qubit with sharp measurements along n_1, n_2, n_3 the sequential correlator is C_ij = n_i . n_j = 2 p_ij - 1 for every state, with p_ij the transition probability; with x = 2p - 1, y = 2q - 1, z = 2r - 1 the four inequalities are the condition |p + q - 1| <= r <= 1 - |p - q| of Accardi and Fedullo (1982) for a Kolmogorov model of the transition probabilities. Their criterion is the Leggett-Garg test of a qubit. Which realist positions a violation excludes is analysed by Maroney and Timpson: in the first instance it shows that the measurements are not non-disturbing at the operational level.",
     ["lg", "accardi", "eln", "mt"],
     "Macrorealism rules out violations of the Leggett-Garg inequalities.",
     "Both assumptions of Leggett and Garg: macrorealism per se and noninvasive measurability.", proof=True)
edge("PS27", "ax-mr", "ax-sumrule", "implies", "theorem",
     "If registering an outcome only conditions a distribution on one sample space, an unread measurement changes nothing: every no-signalling-in-time condition holds. A suitable set of these conditions, with the arrow of time, is also sufficient for the joint distribution (Clemente, Kofler).",
     ["kb", "ck15"],
     "Macrorealism implies the classical sum rule for every sequence of measurements.",
     "Noninvasive measurability is the assumption that carries the implication.")
edge("PS28", "ax-mr", "e-nojoint", "forbids", "theorem",
     "One sample space on which all measured quantities are random variables is a joint distribution for all of them: the common assumption behind Bell, Kochen-Specker-type and Leggett-Garg inequalities (Markiewicz et al.).",
     ["mark", "fine"],
     "Macrorealism rules out the absence of a joint distribution.",
     "All measured quantities defined on one sample space.")
edge("PS29", "ax-mr", "e-ctx", "forbids", "theorem",
     "Reformulated in the framework of GPTs, a theory is macrorealist iff it describes every macroscopic system by a strictly classical (simplicial) GPT; every proof of generalized contextuality on such a system is then a proof that macrorealism fails (Schmid).",
     ["schmid"],
     "Macrorealism rules out generalized contextuality: a proof of contextuality on a system is a proof that the system is not macrorealist.",
     "Macrorealism in Schmid's GPT reformulation.")
edge("PS30", "m-classical", "ax-mr", "equiv", "partial",
     "A simplex theory satisfies macrorealism: its pure states are the values of one random variable, and every measurement has the conditioning instrument. Schmid proposes the converse as the definition: a system is macrorealist iff it is described by a simplicial GPT. The original formulation of Leggett and Garg is weaker and has been read in several ways (Maroney, Timpson), hence the status.",
     ["schmid", "mt"],
     "Classical (simplex) theories are the macrorealist ones.",
     "'Only if' is Schmid's proposed definition, not a theorem about the original formulation.")
edge("PS31", "m-quantum", "ax-mr", "forbids", "theorem",
     "Quantum theory violates macrorealism: sharp measurements of a qubit along three coplanar axes 60 degrees apart give K3 = 3/2 for every state (K31). Experiments are reviewed by Emary, Lambert and Nori.",
     ["lg", "eln"],
     "Quantum theory violates macrorealism.",
     "Sharp measurements with Lüders update; noninvasiveness has to be argued separately in an experiment (clumsiness loophole).")
edge("PS32", "e-lg", "e-ltp", "implies", "theorem",
     "A violated Leggett-Garg inequality implies that NSIT 1(2)3 or NSIT (1)23 fails for the same three measurements (proof with PS25). The violation of a Leggett-Garg inequality is one way in which the law of total probability fails.",
     ["ck15", "hall17", "mt"],
     "A Leggett-Garg violation implies a violation of the law of total probability for the same measurements.",
     "Same three measurements.", proof=True)
edge("PS33", "e-ltp", "e-lg", "not_implies", "theorem",
     "No-signalling in time can be violated where no violation of a Leggett-Garg inequality is possible (Kofler, Brukner). The Leggett-Garg inequalities are not sufficient for macrorealism in the sense of no-signalling in time: 'no Fine theorem for macrorealism' (Clemente, Kofler). Halliwell shows that the three-time inequalities augmented by two-time ones are necessary and sufficient for a weaker notion, tested by different measurements. Examples computed here: the toy bit (delta = 1/2, all Leggett-Garg expressions >= 0); stabilizer states with Pauli measurements (K37 against K38).",
     ["kb", "ck16", "hall17"],
     "The law of total probability can fail without any Leggett-Garg inequality being violated.",
     "Examples: toy bit; qubit stabilizer states with Pauli observables.", proof=True)
edge("PS34", "e-lg", "e-kd", "implies", "derived",
     "For sharp two-valued observables Q_i = P_i(+) - P_i(-) with Lüders update the sequential correlator is C_ij = <{Q_i, Q_j}>/2. The three-time Kirkwood-Dirac distribution Q(a, b, c) = Tr(P_3(c) P_2(b) P_1(a) rho) sums to 1 and its real part has C_12, C_23, C_13 as pair correlators. If the real part is nonnegative it is a joint distribution and every Leggett-Garg inequality holds; a violation therefore forces a negative real part. At two times, 1 + a<Q_1> + b<Q_2> + ab C_12 = 4 Re Q(a, b) (Halliwell 2016). Scope: this is the three-projector distribution. The two-basis distributions of the three pairs can all be nonnegative while K3 = 3/2 (maximally mixed qubit: pair entries >= 1/8, three-time minimum -1/16), so the requirement of a coherent state (REQ.KD), which concerns the two-basis distribution, does not apply.",
     ["hall16"],
     "A Leggett-Garg violation implies that the three-time Kirkwood-Dirac distribution of the three measurements has a negative real part.",
     "Sharp two-valued observables; Lüders update; three-projector Kirkwood-Dirac distribution.")
edge("PS35", "e-weak", "e-lg", "equiv", "partial",
     "For a qubit monitored by a weakly coupled detector, a generalized weak value is non-classical iff a Leggett-Garg inequality can also be violated (Williams, Jordan).",
     ["wj"],
     "In weak-measurement settings, anomalous weak values and Leggett-Garg violations occur together.",
     "The setting of Williams and Jordan: generalized weak values of a solid-state qubit under weak measurement.")
edge("PS36", "e-incomp", "e-lg", "necessary", "derived",
     "If the three sharp observables commute (in the Heisenberg picture), all sequences reproduce the statistics of their joint projective measurement and every Leggett-Garg inequality holds. A violation needs two of them not to commute.",
     ["lg"],
     "With sharp measurements, a Leggett-Garg violation needs observables that do not commute.",
     "Sharp measurements with their Lüders instruments. A more invasive instrument violates the inequalities without any incompatibility.")
edge("PS37", "w-lgi", "e-lg", "pairs", "definition",
     "The inequalities detect the effect. For a qubit with Lüders update K3 <= 3/2. The temporal correlations of sharp sequential measurements are characterised by Budroni et al.; the temporal CHSH scenario obeys the Tsirelson bound (Fritz). A violation rules out macrorealism only if the measurements are noninvasive for a macrorealist system: a clumsy measurement violates the inequalities classically (Wilde, Mizel).",
     ["lg", "budroni", "fritz", "wm"],
     "The Leggett-Garg inequalities detect Leggett-Garg violations.",
     "The verdict depends on how the measurements are implemented.")
edge("PS38", "e-lg", "ax-complex", "not_implies", "counterexample",
     "A Leggett-Garg violation does not need complex amplitudes: three coplanar spin directions, which form a real two-dimensional model, reach K3 = 3/2. In terms of the Gram matrix G of the three correlators, (p + q + r - 1)^2 - 4pqr = -det(G)/4, so the condition of Accardi and Fedullo for a complex Hilbert space model is det G >= 0, and a real model exists iff det G = 0 (their Theorem 9: iff the spin model is coplanar). For a two-level system det G > 0 certifies complex amplitudes; the Leggett-Garg expressions do not see the difference.",
     ["accardi"],
     "Leggett-Garg violations occur in real quantum theory as well: they do not certify complex amplitudes.",
     "Two-level system; a real Hilbert space of larger dimension can reproduce det G > 0.", proof=True)
edge("PS39", "m-stab-even", "e-lg", "forbids", "derived",
     "Qubit stabilizer states with Pauli observables, each measured with its Lüders instrument, violate no three-time Leggett-Garg inequality. Proof: C_ij = <P_i P_j> if the two Paulis commute and 0 otherwise. If all three commute, the expression is the expectation of a pointwise nonnegative function. If exactly one pair anticommutes, the expression is 1 + a<A> + b<B> with A, B the two products of commuting pairs, and A, B anticommute; a stabilizer state has <A>, <B> in {0, 1, -1} with at most one of them nonzero. If two or three pairs anticommute, the expression is 1 + c<A> or 1. Linearity extends the bound to mixtures. Dichotomic coarse-grainings of several Paulis are excluded because their Lüders instruments are not stabilizer operations; with the fine-grained instrument instead the inequalities are violated (expression -3/2 on |00>), which is the clumsiness loophole.",
     [],
     "The qubit stabilizer subtheory shows no Leggett-Garg violation with Pauli observables, although it is contextual.",
     "Three-time inequalities; Pauli observables with their Lüders instruments; any number of qubits; Clifford unitaries and stabilizer ancillas allowed.", proof=True)
edge("PS40", "m-spekkens", "e-lg", "forbids", "partial",
     "A single toy bit with its three measurements and the update rule of the toy theory violates no three-time Leggett-Garg inequality (all 27 triples, all epistemic states: minimum of the expressions 0). Composite toy systems, Gaussian quantum mechanics and the odd-dimensional stabilizer subtheory are not charted (card SG10).",
     ["spekkens07"],
     "A toy bit shows no Leggett-Garg violation.",
     "Single toy bit only; the other epistricted theories are open.", proof=True)

# --- IV. update rule and Gleason -------------------------------------------------------------------
edge("PS41", "p-projE", "p-luders", "subset", "definition",
     "The two-point measurement scheme is a sequence of two sharp energy measurements with Lüders update: a sub-cluster of the sharp sequential measurements.",
     [],
     "The two-point energy measurement scheme is a special case of sharp measurements with Lüders update.",
     "Definition.")
edge("PS42", "p-pauli", "p-luders", "subset", "definition",
     "A Kochen-Specker or Pauli measurement set is used by measuring the compatible sharp observables of one context together, which a Lüders sequence of them does: a sub-cluster of the sharp sequential measurements.",
     [],
     "Measuring the contexts of a Kochen-Specker set is a special case of sharp measurements with Lüders update.",
     "Definition; within a context the order of the measurements does not matter.")
edge("PS43", "ax-gleason", "e-ks", "implies", "theorem",
     "By Gleason's theorem every noncontextual probability measure on the projections of a Hilbert space of dimension at least 3 is given by a density operator and is therefore continuous on the rays; a measure with values 0 and 1 only is not. No dispersion-free noncontextual assignment exists: the Kochen-Specker theorem as a corollary (Bell 1966).",
     ["gleason", "bell66"],
     "Gleason's theorem excludes noncontextual 0/1 assignments to projections: Kochen-Specker contextuality follows.",
     "Dimension at least 3.")
edge("PS44", "ax-gleason", "m-quantum", "generates", "theorem",
     "Given the projections of a Hilbert space as events, noncontextual additive probability assignments are exactly the density operators with the Born rule (Gleason, dimension at least 3; Busch, all dimensions, for effects). The event structure fixes the state space and the probability rule.",
     ["gleason", "busch"],
     "With Hilbert-space projections as events, noncontextual additivity yields the quantum state space and the Born rule.",
     "The event structure is a premise and is not a node of the network; dynamics and composition are not derived.")
edge("PS45", "ax-bayes", "ax-mr", "not_implies", "counterexample",
     "Rescaling on sub-events does not give macrorealism: quantum theory satisfies the former with the Lüders rule (L8) and violates the latter (PS31). On events that are not below the conditioning event the Lüders rule is not the ratio p(A and B)/p(A). Leifer and Spekkens argue that the projection postulate is not the quantum counterpart of Bayesian conditioning but a composition of belief propagation and conditioning; the retrodictive form of the rule is the Petz map (Parzygnat, Buscemi).",
     ["bub", "ls", "pb"],
     "Conditioning in the sense of rescaling on sub-events does not imply macrorealism: quantum theory keeps the first and violates the second.",
     "Whether the Lüders rule should be called Bayesian conditioning is disputed (Bub; Leifer, Spekkens).")

EDGES = [{k: v for k, v in e.items() if not k.startswith("_")} for e in E]
PLAIN = {e["id"]: {"r": e["_r"], "c": e["_c"]} for e in E}

# ----------------------------------------------------------------------------- witness records
WITNESSES = {
    "w-nsit": {"requires": {
        "model": [["ax-sumrule", "a violation falsifies the sum rule for the sequence"], ["m-spekkens", "not specific to quantum theory: the epistricted theories violate the conditions as well (PS7, PS10)"]],
        "state": [["s-coh", "two-time condition: coherence with respect to the first measurement (PS8); the three-time conditions need no property of the initial state"]],
        "process": [["p-luders", "sharp measurements with Lüders update, the least invasive implementation"], ["p-incompset", "two measurements of the sequence must not commute (REQ.NSIT)"]]},
        "blind": [], "note": "Detects measurement disturbance. With a clumsy earlier measurement it fires in a classical theory too; it is a nonclassicality witness only for the least invasive implementation.", "combos": []},
    "w-marg": {"requires": {
        "model": [["m-classical", "nonclassicality required: in a simplex every family of contexts has a joint distribution (PS19)"]],
        "state": [["s-thermal", "none required in general: with a state-independent KS set it fires on every state (N2, PS24)"]],
        "process": [["p-incompset", "incompatible measurements are necessary (REQ.Marg-LP); the contexts must form a cyclic structure (Vorob'ev)"]]},
        "blind": [], "note": "The complete test of which CHSH, KCBS and state-independent KS inequalities are facets (PS22-PS24).", "combos": []},
    "w-lgi": {"requires": {
        "model": [["ax-mr", "a violation falsifies macrorealism for the system, given noninvasive measurements"], ["ax-complex", "not required: coplanar spin directions reach K3 = 3/2 (PS38)"]],
        "state": [["s-thermal", "none required with general sharp measurements: every state violates, the maximally mixed one included (K31)"]],
        "process": [["p-luders", "sharp measurements with Lüders update"], ["p-incompset", "two of the three observables must not commute (REQ.LGI)"]]},
        "blind": [], "note": "State-independent with general sharp measurements; state-dependent inside the Pauli fragment, where it fires only on magic states (K38, K39).", "combos": []},
}

# ----------------------------------------------------------------------------- inclusions used by the engine
INCL_P = [
    {"id": "PS41", "sub": "p-projE", "sup": "p-luders", "scope": []},
    {"id": "PS42", "sub": "p-pauli", "sup": "p-luders", "scope": []},
]
INCL_W = [   # w <= w': whenever w fires on an arrangement, w' fires on it
    {"id": "PS22", "sub": "w-bell", "sup": "w-marg", "scope": []},
    {"id": "PS23", "sub": "w-kcbs", "sup": "w-marg", "scope": []},
    {"id": "PS24", "sub": "w-sic", "sup": "w-marg", "scope": []},
    {"id": "PS25", "sub": "w-lgi", "sup": "w-nsit", "scope": []},
]
CHAIN_FOLLOW_IDS = ["PS9", "PS15", "PS16", "PS17", "PS20", "PS32"]
CHAIN_SKIP_IDS = ["PS44"]
PRESETS = [["s-coh", "p-luders"], ["s-thermal", "p-luders"], ["ax-bayes", "ax-gleason"], ["ax-bayes", "m-classical"], ["e-lg"]]


def extend_net(net, plain):
    """Append the round-5 nodes, edges, readings and witness records to the loaded v2.6 network (in memory)."""
    ids = {n["id"] for n in net["nodes"]}
    for n in NODES:
        assert n["id"] not in ids, n["id"]
        net["nodes"].append(dict(n, round=ROUND))
    ids |= {n["id"] for n in NODES}
    eids = {e["id"] for e in net["edges"]}
    for e in EDGES:
        assert e["id"] not in eids and e["source"] in ids and e["target"] in ids, e["id"]
        net["edges"].append(e)
    assert not set(PLAIN) & set(plain)
    plain.update(PLAIN)
    for w, rec in WITNESSES.items():
        assert w not in net["witnesses"]
        net["witnesses"][w] = rec


# ----------------------------------------------------------------------------- hyperedges
def add_hyper(hyper, refs_of, crefs):
    """hyper(id, sig, tail, head, mod, status, reading, guard, scope, frm, refs, note) - the constructor of build_v3."""
    n0 = [0]

    def h(id, sig, tail, head, mod, status, reading, guard, scope, frm, keys, extra=(), proof=False, note=""):
        hyper(id, sig, tail, head, mod, status, reading, guard, scope, frm, cite(*keys) + list(extra))
        n0[0] += 1
        return check_of(status, keys, proof, note, id)

    C = {}
    # --- detection ---------------------------------------------------------------------------------
    C["K30"] = h("K30", "detect", ["s-coh", "p-luders"], ["w-nsit"], "fires_all", "derived",
                 "Every state that is coherent with respect to a sharp measurement shows signalling in time when that measurement is made first and left unread: some later measurement has different statistics.",
                 "Two-time condition: delta(b) = Tr[P_b (rho - sum_a P_a rho P_a)], nonzero for a suitable P_b iff rho does not commute with every P_a. States that commute with the first measurement, the maximally mixed state among them, give delta = 0 at two times.",
                 ["meas-basis"], ["PS8"], ["li", "se", "kb"])
    C["K31"] = h("K31", "detect", ["p-luders"], ["w-lgi"], "fires_all", "derived",
                 "With sharp measurements and Lüders update every state violates a Leggett-Garg inequality for suitable observables: the violation is a property of the measurements, and the state slot of the record is empty.",
                 "The sequential correlator of sharp two-valued observables is C_ij = <{Q_i, Q_j}>/2. Qubit: C_ij = n_i . n_j for every state, K3 = 3/2 for coplanar axes 60 degrees apart. Dimension d > 2: Q_i = n_i . sigma on a two-dimensional subspace and the identity elsewhere give K3 = 1 + w/2, with w > 0 the weight of the state in the subspace.",
                 [], ["PS26", "PS31"], ["lg", "fritz", "eln"])
    C["K32"] = h("K32", "detect", ["s-cohE", "p-projE"], ["w-nsit"], "fires_all", "derived",
                 "Every energy-coherent state shows signalling in time in the two-point measurement scheme: the first energy measurement, left unread, changes the statistics of the second for a suitable drive between them.",
                 "The first measurement dephases in the energy eigenbasis (P8); delta(b) = Tr[U* P_b U (rho - dephased rho)], nonzero for a suitable unitary U and final projector P_b iff rho does not commute with H.",
                 [], ["P8", "PS8"], ["kb"], extra=refs_of("P8"))
    C["K33"] = h("K33", "detect", ["s-tts", "p-projE"], ["w-nsit"], "blind", "derived",
                 "A state that commutes with the Hamiltonian is not changed by the first energy measurement: the two-point scheme shows no signalling in time on it.",
                 "The first measurement projects onto the eigenspaces of H, with which the state commutes. By the order of the witnesses (PS25) no Leggett-Garg inequality built from such sequences fires either.",
                 [], ["P8"], [])
    C["K34"] = h("K34", "detect", ["s-gauss", "p-gaussU"], ["w-marg"], "blind", "theorem",
                 "Gaussian states measured by homodyne detection after Gaussian operations always have a joint distribution for all the quadratures involved: the Wigner function, which is a probability density whose marginals are the quadrature distributions.",
                 "Continuous variables; all preparations, transformations and measurements Gaussian. By the order of the witnesses (PS22-PS24) this covers the CHSH, KCBS and state-independent KS functionals.",
                 ["cv"], ["K5", "F2"], [], extra=crefs("K5"), note="References of row K5 (v2.6), not re-read in this round; that the marginals of a nonnegative Wigner function are the quadrature distributions is elementary")
    C["K35"] = h("K35", "detect", ["s-stab", "p-clifford"], ["w-marg"], "blind", "theorem",
                 "In the odd-dimensional stabilizer subtheory the context statistics of stabilizer measurements always have a joint distribution: Gross's discrete Wigner function is a probability distribution on phase space whose marginals are the outcome distributions of the Pauli measurements.",
                 "Odd dimension; stabilizer states, Clifford operations, Pauli measurements.",
                 ["odd-d"], ["K7", "C5"], [], extra=crefs("K7"), note="References of row K7 (v2.6), not re-read in this round")
    C["K36"] = h("K36", "detect", ["s-gauss", "p-gaussU"], ["w-nsit"], "fires", "derived",
                 "Signalling in time occurs inside Gaussian quantum mechanics: a position measurement of finite resolution, left unread, broadens the momentum distribution.",
                 "Continuous variables. Gaussian position measurement of resolution s with its Lüders instrument: the unread measurement multiplies <q|rho|q'> by exp(-(q - q')^2 / (8 s^2)), which adds 1/(4 s^2) to the momentum variance (hbar = 1). The fragment is noncontextual (K5, PS10).",
                 ["cv"], ["PS10"], ["brs"])
    C["K37"] = h("K37", "detect", ["s-stab", "p-clifford"], ["w-nsit"], "fires", "derived",
                 "Signalling in time occurs inside the stabilizer subtheory: on the stabilizer state |+>, an unread Pauli Z measurement changes the statistics of a later Pauli X measurement from (1, 0) to (1/2, 1/2).",
                 "Any dimension; shown for a qubit. In odd dimension the fragment is noncontextual (K7, PS10).",
                 [], ["PS10"], [])
    C["K38"] = h("K38", "detect", ["s-stab", "p-clifford"], ["w-lgi"], "blind", "derived",
                 "Stabilizer states of qubits with Pauli observables violate no three-time Leggett-Garg inequality.",
                 "Qubits, any number. The three observables are Pauli operators, each measured with its Lüders instrument; Clifford unitaries between the measurements and stabilizer ancillas are allowed. Proof with PS39. A more invasive instrument for a coarse-grained observable violates the inequalities on stabilizer states (clumsiness).",
                 ["even-d", "sharp-luders"], ["PS39"], [])
    C["K39"] = h("K39", "detect", ["s-magic", "p-clifford"], ["w-lgi"], "fires", "derived",
                 "A magic state can violate a Leggett-Garg inequality with Pauli observables: a qubit with <X> = <Z> = 1/sqrt 2 and an ancilla in |0>, measured with Z on the qubit, Z on the ancilla and X on the qubit, gives 1 - C12 - C23 + C13 = 1 - sqrt 2.",
                 "Qubits; Pauli observables with their Lüders instruments. For one system qubit with Bloch vector r the minimum of the expressions over all Pauli triples is min(0, 1 - |r_i| - |r_j|), taken over the two largest components.",
                 ["even-d", "sharp-luders"], ["PS39"], [])
    C["K39-not"] = h("K39-not", "detect", ["s-magic", "p-clifford"], ["w-lgi"], "not_always", "derived",
                     "Not every magic state does: the qubit state with Bloch vector (0.4, 0.4, 0.4) lies outside the stabilizer octahedron and violates no Leggett-Garg inequality built from Pauli observables.",
                     "One system qubit with stabilizer ancillas: a violation needs |r_i| + |r_j| > 1 for two components, magic needs |r_x| + |r_y| + |r_z| > 1. Inside the Pauli fragment the Leggett-Garg test is a magic witness that is not faithful.",
                     ["even-d", "sharp-luders"], ["PS39"], [])
    C["K40"] = h("K40", "detect", ["s-coh", "p-weak"], ["w-lgi"], "fires", "theorem",
                 "A Leggett-Garg inequality can be violated with weak measurements, which disturb the system arbitrarily little.",
                 "Existence statement: a driven qubit monitored by a weakly coupled detector. Proposed by Ruskov, Korotkov and Mizel; related to weak values by Williams and Jordan; observed by Palacios-Laloy et al.",
                 [], ["PS35"], ["rkm", "wj", "pl"])
    # --- requirements ------------------------------------------------------------------------------
    C["REQ.NSIT"] = h("REQ.NSIT", "require", ["w-nsit"], ["p-incompset"], "requires", "derived",
                      "With sharp measurements and Lüders updates a no-signalling-in-time condition fails only if two measurements of the sequence do not commute.",
                      "Commuting sharp measurements have one joint projective measurement, whose statistics every sequence reproduces. For unsharp measurements non-commutation is needed but incompatibility is not; with a clumsy instrument nothing is needed.",
                      ["sharp-luders"], ["PS9", "PS14"], ["hw"])
    C["REQ.LGI"] = h("REQ.LGI", "require", ["w-lgi"], ["p-incompset"], "requires", "derived",
                     "With sharp measurements and Lüders updates a Leggett-Garg inequality is violated only if two of the three observables do not commute.",
                     "Proof with PS36. With a clumsy instrument nothing is needed (Wilde, Mizel).",
                     ["sharp-luders"], ["PS36", "PS37"], ["wm"])
    C["REQ.Marg-LP"] = h("REQ.Marg-LP", "require", ["w-marg"], ["p-incompset"], "requires", "theorem",
                         "The marginal problem fails only if some measurements of the scenario are incompatible.",
                         "If all are jointly measurable, the parent measurement gives the joint distribution (PS18). The contexts must also form a cyclic structure (Vorob'ev).",
                         [], ["PS18", "PS21"], ["fine", "vorobev"])
    # --- transformation ----------------------------------------------------------------------------
    C["T8"] = h("T8", "transform", ["s-thermal", "p-luders"], ["s-cohE"], "can_create", "derived",
                "A sharp measurement whose outcome is registered can turn a Gibbs state into an energy-coherent state.",
                "The measured observable has a nondegenerate eigenvector that is not an energy eigenvector; on that outcome the state becomes this eigenvector. This is how the three-time conditions fire on states without coherence (K31): the first measurement prepares it.",
                [], ["PS8"], [])
    # --- genesis and logic -------------------------------------------------------------------------
    C["L8"] = h("L8", "logic", ["ax-bayes", "ax-gleason"], ["p-luders"], "jointly_generate", "theorem",
                "If probabilities are a Gleason measure on projections and learning an outcome P rescales the probability of every projection below P, the update is the Lüders rule and no other.",
                "Dimension at least 3. Proof: the updated measure is given by a density operator W' (Gleason); it gives P probability 1, so W' is supported on the range of P; on the projections below P it equals Tr(WQ)/Tr(WP), which fixes W' = PWP/Tr(WP). On events that are not below P the rule is not the ratio p(P and Q)/p(P), and Leifer and Spekkens dispute that it is the quantum counterpart of Bayesian conditioning (PS45).",
                [], ["PS45"], ["bub", "cz", "gleason", "ls"], proof=True)
    C["L9"] = h("L9", "logic", ["ax-gleason", "p-luders"], ["ax-sorkin"], "jointly_imply", "theorem",
                "Born-rule probabilities together with blocking represented by projection give no third-order interference.",
                "Sorkin's setting. P_S(b) = Tr(P_b P_S rho P_S) with P_S the sum of the projectors of the open paths is a sum over pairs of paths, so the alternating sum over the subsets of three paths vanishes: I3 = 0, while I2 is generally nonzero (PS4).",
                [], ["E9", "PS4"], ["sorkin"], extra=[r for r in refs_of("E9") if not r.startswith("Sorkin")], proof=True)
    C["L10"] = h("L10", "logic", ["ax-bayes", "m-classical"], ["ax-mr"], "jointly_imply", "theorem",
                 "On a Boolean event algebra, rescaling on sub-events is Bayes' rule for all events, and an outcome that is not read changes no probability: sequences have one joint distribution, which is macrorealism.",
                 "Every event B splits into its parts inside and outside A, and the part outside gets probability 0, so p(B|A) = p(A and B)/p(A); summing over the outcomes of an unread measurement returns the prior. The classical twin of L8.",
                 [], ["PS30"], ["bub", "schmid"], proof=True)
    return C


# ----------------------------------------------------------------------------- cards
AUDIT = [
    "uncertainty relations (preparation and measurement-disturbance)",
    "logical nonlocality: GHZ and Hardy arguments",
    "monogamy of correlations",
    "teleportation and dense coding",
    "logical pre- and post-selection paradoxes",
    "nonclassicality of light in the sense of the P function: sub-Poissonian statistics, antibunching",
    "indistinguishability and Hong-Ou-Mandel interference",
    "indefinite causal order",
    "Wigner's-friend scenarios",
    "self-testing",
    "reference frames and superselection",
    "Landauer's principle and fluctuation theorems",
    "the quantum Zeno effect",
    "geometric phases and the Aharonov-Bohm effect",
    "catalysis and embezzlement",
    "consistent histories as a framework",
]


def gaps(ctx):
    """ctx: counts computed by the build."""
    return [
        ["H3 · added (v3.1)", "Round 5: probability structure",
         "Added %d nodes, %d binary edges (PS1-PS45) and %d hyperedge records. 'Non-Bayesian statistics' has three inequivalent meanings, and each is now a node with its edges. (I) The law of total probability fails for sequences: the effect 'Violation of the law of total probability', the axiom 'Classical sum rule', the witness NSIT. (II) Compatible contexts have no joint distribution: the effect 'No joint distribution', the witness Marg-LP, of which CHSH, KCBS and the state-independent KS inequalities are facets. (III) The update is not conditioning on one sample space: the axioms 'Bayesian conditioning' and 'Macrorealism' and the process cluster 'Sharp measurements with Lüders update'. The Leggett-Garg nodes, absent before, connect (I) and (III). Relations: (I) does not imply (II) (PS11) and does not imply contextuality (PS10); a Leggett-Garg violation implies (I) (PS32), not conversely (PS33); (II) implies generalized contextuality for sharp measurements (PS20); macrorealism excludes all three (PS26-PS29)." % (ctx["nodes"], ctx["edges"], ctx["hyper"])],
        ["H4 · derived (v3.1)", "Four statements derived in round 5",
         "(1) The criterion of Accardi and Fedullo (1982) for a Kolmogorov model of three transition probabilities is the set of three-time Leggett-Garg inequalities for a qubit, with C = 2p - 1 (PS26); their condition for a complex model is det G >= 0 for the Gram matrix of the correlators, and a real model needs det G = 0 (PS38). (2) With general sharp measurements every state violates a Leggett-Garg inequality (K31), whereas inside the Pauli fragment of qubits stabilizer states never do and some magic states do (K38, K39, K39-not, PS39): there the test is a magic witness that is not faithful. (3) Signalling in time occurs in every noncontextual fragment of the network (PS7, K36, K37). (4) Unavoidable violations of the law of total probability exist exactly in non-classical theories (PS5 = A1 with PS9). Proofs are with the records; tools/check_round5.py evaluates each numerically."],
        ["H5 · method (v3.1)", "Two extensions of the transfer calculus",
         "A positive record may leave the state slot empty: 'every state fires' (K31). Witnesses may be ordered: w below w' when w' fires wherever w does; then firing moves up and blindness moves down the order (PS22-PS25). With these, %d of %d state x process x witness tuples are charted (%d by records alone). On the %d tuples of v3.0 no verdict changes, and %d that were uncharted become charted through the order of the witnesses." % (ctx["charted"], ctx["tuples"], ctx["stored"], ctx["v30_tuples"], ctx["v30_newly_charted"])],
        ["SG10 · open", "Leggett-Garg inequalities inside the noncontextual shell",
         "Signalling in time occurs in Gaussian quantum mechanics, in the odd-dimensional stabilizer subtheory and in the toy theory (K36, K37, PS7). Whether a Leggett-Garg inequality is violated there, with the least invasive instruments the fragment offers, is charted only for a single toy bit (no: PS40). Open: sign-of-quadrature observables with Gaussian instruments; two-valued coarse-grainings of Pauli measurements in odd dimension; composite toy systems. The tuples Gaussian x Gaussian ops x LGI and Stabilizer x Clifford x LGI in odd dimension are uncharted."],
        ["SG11 · open", "A faithful sequential witness of magic",
         "K38 and K39 show that three-time Leggett-Garg expressions with Pauli observables are nonnegative on the stabilizer polytope and negative on some magic states; K39-not shows that they miss others. Open: whether inequalities with more measurement times, or with more qubits per observable, detect every magic state, and whether the stabilizer bound survives beyond three times."],
        ["SG12 · audit", "Relevant notions that are still not nodes",
         "A search of the node and edge lists on %s found no node for: %s. Some of these appear in edge statements. They were not added in this round; each needs its own literature pass." % (DATE, "; ".join(AUDIT))],
    ]


# ----------------------------------------------------------------------------- page (v31.html) built from the v3 template
def patch_template(tpl):
    def rep(old, new, count=1):
        nonlocal tpl
        assert tpl.count(old) == count, (tpl.count(old), old[:70])
        tpl = tpl.replace(old, new)

    rep("<title>Nonclassicality Hypergraph</title>", "<title>Nonclassicality Hypergraph 3.1</title>")
    rep("<h1>Nonclassicality Network III: hypergraph form</h1>", "<h1>Nonclassicality Network III.1: probability structure</h1>")
    a = tpl.index('<p class="sub">'); b = tpl.index("</p>", a) + 4
    tpl = tpl[:a] + ('<p class="sub">Version 3.1 adds to the hypergraph of version 3.0 the three senses in which quantum statistics are called '
                     '<b>non-Bayesian</b>: the law of total probability fails for sequences, compatible contexts have no joint distribution, and the state update '
                     'is not conditioning on one sample space. With them come the Leggett-Garg nodes, the Lüders rule and Gleason\'s theorem. New boxes have a dashed outline; '
                     'the switch <b>only round 5</b> shows the additions alone. Everything of version 3.0 is unchanged; pages 1, 1b, 2, 2b, 2.6 and 3 are preserved.</p>') + tpl[b:]
    rep('<b>binary edges</b>&nbsp;(v2.6, <span id="n-bin"></span>)', '<b>binary edges</b>&nbsp;(<span id="n-bin"></span>)')
    rep('<b>hyperedges</b>&nbsp;(v3, <span id="n-hyp"></span>)', '<b>hyperedges</b>&nbsp;(<span id="n-hyp"></span>)')
    rep('    <span class="lbl" style="margin-left:10px">Signatures</span>',
        '    <label class="fl sep"><input type="checkbox" id="f-new"><b>only round 5</b>&nbsp;(v3.1)</label>\n    <span class="lbl" style="margin-left:10px">Signatures</span>')
    rep("A curve between two boxes is a binary edge of v2.6:", "A curve between two boxes is a binary edge:")
    rep(".node.faded{opacity:.22;}", ".node.faded{opacity:.22;}\n.node.new rect.box{stroke:var(--accent);stroke-dasharray:5 3;}")
    rep('<p class="note">The binary edges of v2.6, unchanged, each with a plain reading, conditions, the technical statement and references.',
        '<p class="note">The binary edges: the 156 of v2.6, unchanged, and the 45 of round 5 (group PS, first). Each has a plain reading, conditions, the technical statement, references and, for round 5, how the statement was verified.')
    rep('<p class="note">The gap and proposition cards of v2.6, followed by the cards of the hypergraph round (H1, H2, SG8, SG9).</p>',
        '<p class="note">The gap and proposition cards of v2.6, the cards of the hypergraph round (H1, H2, SG8, SG9) and the cards of round 5 (H3, H4, H5, SG10, SG11, SG12).</p>')
    rep('fetch("hypergraph_v3.json")', 'fetch("hypergraph_v3.1.json")')
    rep("The data file hypergraph_v3.json could not be loaded.", "The data file hypergraph_v3.1.json could not be loaded.")
    rep('const names = {GN:"GN', 'const names = {PS:"PS · Round 5: probability structure - sum rule, joint distributions, Leggett-Garg, update rule (2026-11-29)", GN:"GN')
    rep('const PRESETS = [["s-ent","p-incompset"],', 'const PRESETS = [' + ",".join("[" + ",".join('"%s"' % x for x in p) + "]" for p in PRESETS) + ',["s-ent","p-incompset"],')
    rep("let showBin = true, showHyp = true;", "let showBin = true, showHyp = true, onlyNew = false;")
    rep("  return !showBin || hiddenStatuses.has(s) || (pol !== \"open\" && hiddenPols.has(pol));",
        "  return !showBin || (onlyNew && e.round !== 5) || hiddenStatuses.has(s) || (pol !== \"open\" && hiddenPols.has(pol));")
    rep("  return !showHyp || hiddenSigs.has(h.sig) || hiddenStatuses.has(h.status) || hiddenPols.has(hpol(h));",
        "  return !showHyp || (onlyNew && h.round !== 5) || hiddenSigs.has(h.sig) || hiddenStatuses.has(h.status) || hiddenPols.has(hpol(h));")
    rep('    if(layer === "hyp") showHyp = cb.checked;', '    if(layer === "hyp") showHyp = cb.checked;\n    if(cb.id === "f-new") onlyNew = cb.checked;')
    rep('const g = el("g", {class:"node", transform:', 'const g = el("g", {class:"node" + (n.round === 5 ? " new" : ""), transform:')
    # verification line in the detail panel and in the two catalogs
    rep('    ${refsHtml(e.refs)}`;\n  document.getElementById("backbtn").addEventListener("click", () => selectNode(e.source));',
        '    ${refsHtml(e.refs)}${checkHtml(e)}`;\n  document.getElementById("backbtn").addEventListener("click", () => selectNode(e.source));')
    rep('    ${refsHtml(h.refs)}`;\n  document.getElementById("backbtn").addEventListener("click", () => selectNode(h.tail[0]));',
        '    ${refsHtml(h.refs)}${checkHtml(h)}`;\n  document.getElementById("backbtn").addEventListener("click", () => selectNode(h.tail[0]));')
    rep("function nodeLink(id){",
        'function checkHtml(x){ return x.check ? `<p class="stmt nt" style="font-size:12.5px"><b>Verification.</b> ${esc(x.check)}</p>` : ""; }\nfunction nodeLink(id){')
    rep("${h.from.map(esc).join(\", \")}</div>` : \"\"}${refsHtml(h.refs)}</td></tr>`",
        "${h.from.map(esc).join(\", \")}</div>` : \"\"}${refsHtml(h.refs)}${checkHtml(h)}</td></tr>`")
    rep('<span class="nt" style="font-size:12px">${esc(e.statement)}</span>${refsHtml(e.refs)}</td></tr>`',
        '<span class="nt" style="font-size:12px">${esc(e.statement)}</span>${refsHtml(e.refs)}${checkHtml(e)}</td></tr>`')
    # wording that named v2.6 as the binary layer
    rep("Network v2.6 joins these boxes by ${DATA.edges.length} edges with one premise and one conclusion.",
        "The binary layer joins these boxes by ${DATA.edges.length} edges with one premise and one conclusion (156 from v2.6, ${DATA.edges.length - 156} added in round 5).")
    rep("Version 3 records such a statement as one <b>hyperedge</b> with all its premises, ${DATA.hyper.length} of them in seven signatures.",
        "Such a statement is recorded as one <b>hyperedge</b> with all its premises, ${DATA.hyper.length} of them in seven signatures (101 from v3.0).")
    rep("The v2.6 rule on the v2.6 records settles ${CL.v26_rule_settled}.`;",
        "The v2.6 rule on the v2.6 records settles ${CL.v26_rule_settled} of the ${CL.v26_tuples} tuples of v2.6.`;")
    return tpl


# ----------------------------------------------------------------------------- the note of the round (catalog/round5_probability_structure.md)
PROOFS = [
    ("D1. The criterion of Accardi and Fedullo is the Leggett-Garg test of a qubit (PS26, PS38)",
     "Let A, B, C be two-valued sharp observables of a qubit along unit vectors n_1, n_2, n_3, with transition probabilities p = |<a|b>|^2, q = |<b|c>|^2, r = |<a|c>|^2 between the +1 eigenvectors. "
     "Then p = (1 + n_1 . n_2)/2, and the sequential correlator with Lüders update is C_12 = <{A, B}>/2 = n_1 . n_2 for every state. Put x = 2p - 1 = C_12, y = 2q - 1 = C_23, z = 2r - 1 = C_13. "
     "The inequality r >= |p + q - 1| is 1 + z >= |x + y|, i.e. 1 + z - x - y >= 0 and 1 + z + x + y >= 0; the inequality r <= 1 - |p - q| is 1 - z >= |x - y|, i.e. 1 - z - x + y >= 0 and 1 - z + x - y >= 0. "
     "These are the four expressions 1 + s x + s' y + s s' z >= 0. So Theorem 2 of Accardi and Fedullo (a Kolmogorov model exists iff |p + q - 1| <= r <= 1 - |p - q|) is the statement that the three-time Leggett-Garg inequalities hold. "
     "Further, (p + q + r - 1)^2 - 4pqr = -(1 + 2xyz - x^2 - y^2 - z^2)/4 = -det(G)/4 with G the Gram matrix of n_1, n_2, n_3, so their condition for a complex Hilbert space model, |p + q + r - 1| <= 2 sqrt(pqr), is det G >= 0, and equality (a real model, their Theorem 9: a coplanar triple) is det G = 0."),
    ("D2. With sharp measurements and Lüders update every state violates a Leggett-Garg inequality (K31)",
     "For a sharp two-valued observable Q with projectors P(+), P(-) = (1 +- Q)/2 one has P(+) rho P(+) - P(-) rho P(-) = (Q rho + rho Q)/2, so the correlator of Q_i followed by Q_j is C_ij = Tr(Q_j {Q_i, rho})/2 = <{Q_i, Q_j}>/2. "
     "Qubit: {n_i . sigma, n_j . sigma}/2 = (n_i . n_j) 1, so C_ij = n_i . n_j for every state, and coplanar axes 60 degrees apart give K3 = 1/2 + 1/2 + 1/2 = 3/2. "
     "Dimension d > 2: choose a two-dimensional subspace on which the state has weight w > 0 and put Q_i = n_i . sigma on it and the identity on its complement. Then {Q_i, Q_j}/2 is (n_i . n_j) 1 on the subspace and 1 on the complement, C_ij = w n_i . n_j + (1 - w), and K3 = 1 + w/2 > 1."),
    ("D3. In the Pauli fragment of qubits the Leggett-Garg test is a magic witness (K38, K39, K39-not, PS39)",
     "Pauli observables P_1, P_2, P_3 on any number of qubits, each with its Lüders instrument: C_ij = <P_i P_j> if P_i and P_j commute and 0 if they anticommute. "
     "Write L = 1 + s C_12 + s' C_23 + s s' C_13. (a) All three commute: L is the expectation of 1 + s q_1 q_2 + s' q_2 q_3 + s s' q_1 q_3 in the joint distribution of the three, and this function is nonnegative on values +1, -1. "
     "(b) Exactly one pair anticommutes, say P_1 and P_3: L = 1 + s<A> + s'<B> with A = P_1 P_2 and B = P_2 P_3; AB = P_1 P_3 and BA = P_3 P_1 = -P_1 P_3, so A and B anticommute. The other two choices of the pair are the same up to relabelling. "
     "(c) Two or three pairs anticommute: L = 1 + c<A> with |c| = 1, or L = 1. "
     "For a pure stabilizer state the expectation of a Pauli operator is 0, 1 or -1, and two anticommuting Paulis cannot both have a nonzero expectation (if <A> = +-1 the state is an eigenvector of A and <B> = <ABA> = -<B>). So L >= 0 in every case, and by linearity on the whole stabilizer polytope. "
     "For general states case (b) gives L = 1 - |<A>| - |<B>| at best, which is negative for <A> = <B> = 1/sqrt 2: the state with Bloch vector (1, 0, 1)/sqrt 2 on one qubit, an ancilla in |0>, and P_1 = Z x 1, P_2 = 1 x Z, P_3 = X x 1. "
     "For one system qubit with Bloch vector r and stabilizer ancillas, A = sigma_i x R and B = sigma_j x R' anticommute; if i = j, or one of them is the identity on the system, R and R' anticommute and one ancilla expectation vanishes; otherwise |<A>| + |<B>| <= |r_i| + |r_j| with i different from j. "
     "So a violation needs |r_i| + |r_j| > 1 for two components, whereas magic is |r_x| + |r_y| + |r_z| > 1: the state (0.4, 0.4, 0.4) is magic and violates nothing. "
     "The statement concerns Pauli observables with their own Lüders instruments. A two-valued coarse-graining of several commuting Paulis has a Lüders instrument that is not a stabilizer operation; measured with the fine-grained instrument it disturbs more than its own Lüders instrument would, and the inequalities are then violated on stabilizer states (value -3/2 on |00> with two trivial observables implemented by unread measurements in the Z x Z and X x X bases)."),
    ("D4. Unavoidable violations of the law of total probability characterise non-classical theories (PS5, PS9)",
     "Let {I_a} be an instrument of A (positive maps summing to a channel, with I_a*(1) = A_a) and B a measurement. If sum_a I_a*(B_b) = B_b for all b, put G(a, b) = I_a*(B_b). Then G(a, b) >= 0, sum_b G(a, b) = I_a*(1) = A_a and sum_a G(a, b) = B_b: G is a joint measurement of A and B. "
     "Contrapositive: if A and B are incompatible, every instrument of A changes the statistics of B for some state. The argument uses only that an operation followed by an effect is an effect, so it holds in any GPT. "
     "By A1 (Plavala) a finite-dimensional GPT with all effects allowed has an incompatible pair iff its state space is not a simplex. In a simplex the instrument that multiplies each pure state by the value of the effect on it changes no later statistics. Together: every measurement has a non-disturbing implementation iff the theory is classical."),
    ("D5. A violated Leggett-Garg inequality implies a violated no-signalling-in-time condition (PS25, PS32)",
     "Four runs: three with two of the measurements, one with all three, giving p_12, p_23, p_13 and p_123. Summing p_123 over the last outcome gives p_12, because the third measurement comes later. "
     "NSIT 1(2)3 says that summing p_123 over the middle outcome gives p_13; NSIT (1)23 says that summing over the first gives p_23. If both hold, the three pair distributions are marginals of p_123, the correlators are those of one joint distribution on {+1, -1}^3, and 1 + s C_12 + s' C_23 + s s' C_13 >= 0. "
     "The maximally mixed qubit shows that the three-time condition is the one that matters: NSIT (1)23 holds, NSIT 1(2)3 fails (defect 3/16 for the axes of D2), and K3 = 3/2."),
    ("D6. A Leggett-Garg violation forces a negative real part of the three-time Kirkwood-Dirac distribution (PS34)",
     "Q(a, b, c) = Tr(P_3(c) P_2(b) P_1(a) rho) sums to 1. Summing over c gives Tr(P_2(b) P_1(a) rho), whose real part has the correlator Re<Q_2 Q_1> = <{Q_1, Q_2}>/2 = C_12; likewise for the other two pairs. "
     "If Re Q >= 0 it is a probability distribution on {+1, -1}^3 with pair correlators C_12, C_23, C_13, and the inequalities hold. "
     "The state need not be coherent in any basis: for the maximally mixed qubit and the axes of D2 the pair distributions have entries 3/8 and 1/8, and the three-time distribution has the entry -1/16."),
    ("D7. The Lüders rule as conditioning (L8), and its classical twin (L10)",
     "Let mu be a probability measure on the projections of a Hilbert space of dimension at least 3, mu(Q) = Tr(WQ) by Gleason, and P a projection with mu(P) > 0. Suppose mu_P is a probability measure on the projections with mu_P(Q) = mu(Q)/mu(P) for all Q <= P. "
     "By Gleason mu_P(Q) = Tr(W'Q). mu_P(P) = 1 gives W' = P W' P. For every unit vector v in the range of P, <v|W'|v> = <v|W|v>/Tr(WP) = <v|PWP|v>/Tr(WP), and a Hermitian operator on the range of P is fixed by these numbers: W' = PWP/Tr(WP). "
     "On a Boolean algebra the same requirement gives p(B|A) = p(B and A|A) + p(B and not-A|A) = p(A and B)/p(A), Bayes' rule on all events; summing over the cells of a partition returns p(B): no signalling in time."),
    ("D8. Two-path interference and the law of total probability (PS4, L9)",
     "With P_S the sum of the projectors of the open alternatives, P_S(b) = Tr(P_b P_S rho P_S) = sum over a, a' in S of T(a, a'), T(a, a') = Tr(P_b P_a rho P_a'). "
     "Hence I2(a, a'; b) = T(a, a') + T(a', a) = 2 Re T(a, a'), delta(b) = p(b) - sum_a T(a, a) = sum over pairs of I2, and every alternating sum over the subsets of three alternatives vanishes, because each T(a, a') involves at most two of them: I3 = 0."),
]


def md_note(data):
    N = {n["id"]: n for n in data["nodes"]}
    lab = lambda i: N[i]["label"]
    cs = lambda t: str(t).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace("|", "\\|")
    sym = {"implies": "⇒", "equiv": "⇔", "necessary": "necessary for", "not_implies": "⇏", "forbids": "⊣", "excludes": "⇔¬", "pairs": "detects",
           "subset": "⊂", "generates": "generates"}
    new_e = [e for e in data["edges"] if e.get("round") == ROUND]
    new_h = [h for h in data["hyper"] if h.get("round") == ROUND]
    c = data["closure"]
    L = []
    L.append("# Nonclassicality Network III.1, round 5: probability structure (v3.1, %s)\n" % DATE)
    L.append("Generated by `tools/build_v31.py` from `tools/round5.py`; do not edit by hand. The statements, proofs and readings of this round were produced by an AI assistant and have not been reviewed by the author of the network. "
             "Version 3.0 is unchanged: its nodes, edges, hyperedges and verdicts are all present in version 3.1 as they were (checked by `tools/test_hyperclosure.py`).\n")
    L.append("## 1. What was missing\n")
    L.append("The network had no node for 'non-Bayesian' or 'non-Kolmogorovian' statistics, and none for the Leggett-Garg inequalities. The expression has three meanings in the literature, which are not equivalent:\n")
    L.append("| Meaning | Statement | Nodes of this round |")
    L.append("|---|---|---|")
    L.append("| I. The law of total probability fails for sequences | p(b) differs from sum_a p(a) p(b\\|a) when the intermediate measurement is made and not read (Feynman; Accardi) | Classical sum rule (axiom); Violation of the law of total probability (effect); No-signalling-in-time conditions (witness) |")
    L.append("| II. No joint distribution | the distributions of compatible contexts are not marginals of one distribution (Fine; Pitowsky; Abramsky, Brandenburger) | No joint distribution for compatible contexts (effect); Marginal-problem linear program (witness) |")
    L.append("| III. The update is not conditioning on one sample space | measuring changes the state beyond conditioning (Leggett, Garg; Bub; Leifer, Spekkens) | Bayesian conditioning (axiom); Macrorealism (axiom); Sharp measurements with Lüders update (process cluster) |")
    L.append("")
    L.append("The Leggett-Garg effect and witness connect I and III; Gleason's theorem enters as the axiom from which, with conditioning on sub-events, the Lüders rule follows (L8).\n")
    L.append("Relations established in this round: I does not imply II (PS11) and does not imply contextuality (PS10); a Leggett-Garg violation implies I (PS32) and not conversely (PS33); II implies generalized contextuality for sharp measurements (PS20); macrorealism excludes I, II and the Leggett-Garg effect (PS26 to PS29); I holds unavoidably exactly in non-classical theories (PS5).\n")
    L.append("## 2. Nodes added (%d)\n" % len(NODES))
    L.append("| ID | Layer | Label | Definition |")
    L.append("|---|---|---|---|")
    for n in NODES:
        L.append("| `%s` | %s | %s | %s |" % (n["id"], n["type"], cs(n["label"]), cs(n["def"])))
    L.append("")
    L.append("## 3. Two extensions of the transfer calculus\n")
    L.append("Notation as in `catalog/hypergraph_v3_method.md`: fires(S, P; w) means that some state of the cluster S fires the witness w under some arrangement inside the process cluster P; fires_all, blind and not_always are the other three quantifier patterns.\n")
    L.append("**State-independent records.** fires_all(-, P; w) means: every state fires w under some arrangement inside P. *Proposition 6.* fires_all(-, P; w) implies fires_all(s, p; w) for every state cluster s and every process cluster p that contains P. *Proof.* A state of s is a state, and an arrangement inside P is an arrangement inside p. ∎\n")
    L.append("**Order of witnesses.** w ≤ w' means: whenever w fires on a state with an arrangement, w' fires on the same state with an arrangement of the same process cluster. *Proposition 7.* If w ≤ w', then fires(S, P; w) implies fires(S, P; w'); fires_all(S, P; w) implies fires_all(S, P; w'); blind(S, P; w') implies blind(S, P; w); not_always(S, P; w') implies not_always(S, P; w). A verdict 'hidden' on w' gives 'blind' on w, since the resource that w' detects need not be the one that w detects. *Proof.* The first two are the definition applied to the state and arrangement that fire w. The last two are their contrapositives, state by state. ∎\n")
    L.append("Arcs of the order used: " + "; ".join("%s ≤ %s (%s)" % (cs(lab(a["sub"])), cs(lab(a["sup"])), a["id"]) for a in INCL_W) + ". In each case the larger witness fires on the same data; for PS25 the no-signalling-in-time test needs the additional run in which all three measurements are made, with the same instruments.\n")
    L.append("Not ordered, on purpose: the Leggett-Garg inequalities are not placed below the marginal-problem program. The program is defined for compatible contexts, and placing sequences under it would transfer its blindness on the Gaussian and odd-dimensional stabilizer fragments (K34, K35) to sequential tests, where it is false for no-signalling in time (K36, K37) and unknown for the Leggett-Garg inequalities (card SG10).\n")
    L.append("Both extensions leave the version 3.0 results as they were: version 3.0 has no record with an empty state slot and no order of witnesses.\n")
    L.append("**Implementation of the measurements.** A no-signalling-in-time condition or a Leggett-Garg inequality can be violated in a classical theory by a measurement that disturbs more than necessary (Wilde, Mizel). The records of this round therefore refer to the least invasive implementation: the process cluster `p-luders` by definition, the requirement records and the rows on the Clifford cluster through the scope token `sharp-luders`. Without it REQ.NSIT and REQ.LGI are false.\n")
    L.append("## 4. Binary edges added (%d)\n" % len(new_e))
    L.append("| ID | Edge | Kind · status | Reading. Conditions | Technical statement | References | Verification |")
    L.append("|---|---|---|---|---|---|---|")
    for e in new_e:
        pl = data["plain"][e["id"]]
        L.append("| %s | %s %s %s | %s · %s | %s *Conditions:* %s | %s | %s | %s |" % (
            e["id"], cs(lab(e["source"])), sym[e["kind"]], cs(lab(e["target"])), e["kind"], e["status"], cs(pl["r"]), cs(pl["c"]), cs(e["statement"]), cs("; ".join(e["refs"])), cs(e["check"])))
    L.append("")
    L.append("## 5. Hyperedge records added (%d)\n" % len(new_h))
    L.append("| ID | Premises | Relation | Conclusions | Status | Reading. Conditions | Scope | References | Verification |")
    L.append("|---|---|---|---|---|---|---|---|---|")
    for h in new_h:
        L.append("| %s | %s | %s | %s | %s | %s *Conditions:* %s | %s | %s | %s |" % (
            h["id"], " + ".join(cs(lab(t)) for t in h["tail"]), cs(data["meta"]["hypergraph"]["modalities"][h["mod"]]), "; ".join(cs(lab(t)) for t in h["head"]), h["status"],
            cs(h["reading"]), cs(h["guard"]), ", ".join(h["scope"]), cs("; ".join(h["refs"])), cs(h["check"])))
    L.append("")
    L.append("## 6. Proofs of the derived statements\n")
    for title, body in PROOFS:
        L.append("**%s.** %s\n" % (title, cs(body)))
    L.append("Numerical evaluation of each derived statement: `python3 tools/check_round5.py`.\n")
    L.append("## 7. Census\n")
    L.append("- Nodes %d, binary edges %d, hyperedge records %d." % (len(data["nodes"]), len(data["edges"]), len(data["hyper"])))
    L.append("- State x process x witness tuples: %d (14 x 14 x 20). Charted by the records alone: %d. Charted after transfer: %d (blind %d, hidden %d, fires on every state %d, fires %d, mixed %d, split %d, does not always fire %d). Uncharted: %d. Conflicts: %d." % (
        c["tuples"], c["stored"]["charted"], c["full"]["charted"], c["full"].get("blind", 0), c["full"].get("hidden", 0), c["full"].get("fires_all", 0), c["full"].get("fires", 0),
        c["full"].get("mixed", 0), c["full"].get("split", 0), c["full"].get("not_always", 0), c["full"]["uncharted"], c["full"].get("conflict", 0)))
    L.append("- On the %d tuples of version 3.0: %d verdicts changed; %d uncharted tuples became charted, all three through the order of the witnesses (Stabilizer x Clifford on CHSH and on the state-independent KS sets in odd dimension; Gaussian x Gaussian operations on the state-independent KS sets)." % (
        c["v30_compare"]["tuples"], len(c["v30_compare"]["changed"]), c["v30_compare"]["newly_charted"]))
    for w in ("w-nsit", "w-lgi", "w-marg"):
        pw = c["per_witness"][w]
        L.append("- %s: %d of 196 tuples charted (%s)." % (lab(w), sum(pw["full"].values()), ", ".join("%s %d" % kv for kv in sorted(pw["full"].items()))))
    L.append("- New mixed tuple: Magic states x Clifford operations on the Leggett-Garg inequalities (K39 and K39-not).")
    L.append("- New two-step pathways: " + "; ".join("%s + %s → %s, then %s → %s (%s)" % (lab(q["s1"]), lab(q["p1"]), lab(q["s2"]), lab(q["p2"]), lab(q["w"]), " then ".join(q["by"]))
                                                   for q in c["paths2"] if N[q["w"]].get("round") == ROUND) + ".")
    L.append("")
    L.append("## 8. References of this round and how each was checked\n")
    L.append("| Reference | Check |")
    L.append("|---|---|")
    for k, (full, lvl) in REFS.items():
        L.append("| %s | %s |" % (cs(full), LEVEL_WORD[lvl]))
    L.append("")
    L.append("Bibliographic data were checked against Crossref or the arXiv listing on %s. 'Content from memory' means that the statement attributed to the paper was not re-read in this round; the cases that matter are named in section 9.\n" % DATE)
    L.append("## 9. Limits\n")
    L.append("- Section 2 of Feynman (1948), on the failure of the classical composition law, was not re-read; the statement in PS6 is from memory, as is the formula of Fuchs and Schack quoted there (their abstract does not contain it). The statements of Fine (1982), Vorob'ev (1962), Leggett and Garg (1985), Gleason (1957), Bell (1966), Busch (2003), Bub (1977) and Spekkens (2007) are used at textbook level and were not re-read either.")
    L.append("- PS20 uses a step from the body of Spekkens (2005), that preparation noncontextuality gives outcome determinism for sharp measurements; only the abstract was read in this round.")
    L.append("- PS30 records Schmid's proposal as an equivalence with status 'partial': it is a definition he argues for, not a theorem about the formulation of Leggett and Garg.")
    L.append("- K38 and PS39 are proved for three-time inequalities and Pauli observables. Inequalities with more times, coarse-grained observables and odd dimension are open (cards SG10, SG11).")
    L.append("- PS40 is computed for a single toy bit.")
    L.append("- K40 is an existence statement taken from titles and abstracts (Ruskov et al.; Williams, Jordan; Palacios-Laloy et al.); the experimental paper was not read.")
    L.append("- The clumsiness loophole is handled by scope, not by a node: there is no node for 'invasive classical measurement'.")
    L.append("- Notions found absent and not added in this round: " + "; ".join(AUDIT) + ".")
    L.append("- The repository's concept paper (`paper/`) and the combined paper do not mention this round.")
    L.append("")
    return "\n".join(L)
