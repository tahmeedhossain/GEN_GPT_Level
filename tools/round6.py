#!/usr/bin/env python3
"""round6.py - the records added in round 6 (version 3.2).

Two things.

(A) The sixteen notions that the audit of round 5 (card SG12) found absent are added as nodes with
    their edges: uncertainty relations, GHZ and Hardy arguments, monogamy, teleportation and dense
    coding, pre- and post-selection paradoxes, P-function nonclassicality, Hong-Ou-Mandel
    interference, indefinite causal order, Wigner's-friend scenarios, self-testing, reference frames,
    Landauer's principle and fluctuation theorems, the Zeno effect, geometric phases and the
    Aharonov-Bohm effect, catalysis and embezzlement, consistent histories.

(B) Families inside a layer.  FAMILY lists, layer by layer, the recorded edges that say "a is a
    special case of b".  tools/families.py computes from them the nested families that the page
    draws inside each column, the inclusions that follow by composition, the model x effect
    incidence table, the inclusions that a model refutes and the unrecorded ones that survive.

(C) Sub-clusters of the state layer.  The mixed tuples of the transfer calculus (a witness fires for
    some states of a cluster and provably not for others) name clusters that are too coarse.  The
    ones with a standard name are added as nodes inside the cluster they refine: steerable and
    Bell-nonlocal states, pure entangled states, graph states, bound magic states, coherent, squeezed
    and Fock states.

This module only holds data.  tools/build_v3.py reads it when GEN_VARIANT=3.2 (tools/build_v32.py).
Versions 3.0 and 3.1 are not affected.

Verification levels as in round5.py: "abstract" = the abstract was read on 2026-11-30, "bib" =
bibliographic data checked against Crossref or the arXiv listing, content used from memory.
"""
import round5 as R5

ROUND = 6
DATE = "2026-11-30"

REFS = {
    "mu": ("Maassen, Uffink, PRL 60, 1103 (1988)", "bib"),
    "berta": ("Berta, Christandl, Colbeck, Renes, Renner, Nat. Phys. 6, 659 (2010)", "abstract"),
    "ow": ("Oppenheim, Wehner, Science 330, 1072 (2010)", "abstract"),
    "blw": ("Busch, Lahti, Werner, PRL 111, 160405 (2013)", "abstract"),
    "ghsz": ("Greenberger, Horne, Shimony, Zeilinger, Am. J. Phys. 58, 1131 (1990)", "bib"),
    "mermin_a": ("Mermin, PRL 65, 1838 (1990)", "bib"),
    "mermin_b": ("Mermin, PRL 65, 3373 (1990)", "bib"),
    "hardy": ("Hardy, PRL 71, 1665 (1993)", "bib"),
    "ab": ("Abramsky, Brandenburger, NJP 13, 113036 (2011)", "abstract"),
    "ckw": ("Coffman, Kundu, Wootters, PRA 61, 052306 (2000)", "abstract"),
    "toner": ("Toner, Proc. R. Soc. A 465, 59 (2009)", "abstract"),
    "mag": ("Masanes, Acin, Gisin, PRA 73, 012112 (2006)", "abstract"),
    "bbcjpw": ("Bennett, Brassard, Crepeau, Jozsa, Peres, Wootters, PRL 70, 1895 (1993)", "bib"),
    "bw": ("Bennett, Wiesner, PRL 69, 2881 (1992)", "bib"),
    "hhh": ("Horodecki, Horodecki, Horodecki, PRA 60, 1888 (1999)", "abstract"),
    "css": ("Cavalcanti, Skrzypczyk, Supic, PRL 119, 110501 (2017)", "abstract"),
    "spekkens07": ("Spekkens, PRA 75, 032110 (2007)", "abstract"),
    "brs": ("Bartlett, Rudolph, Spekkens, PRA 86, 012103 (2012)", "bib"),
    "sqq": ("Spekkens, arXiv:1409.5041 (2014)", "bib"),
    "abl": ("Aharonov, Bergmann, Lebowitz, Phys. Rev. 134, B1410 (1964)", "bib"),
    "av": ("Aharonov, Vaidman, J. Phys. A 24, 2315 (1991)", "bib"),
    "ls05": ("Leifer, Spekkens, PRL 95, 200405 (2005)", "abstract"),
    "pl15": ("Pusey, Leifer, EPTCS 195, 295 (2015)", "abstract"),
    "glauber": ("Glauber, Phys. Rev. 131, 2766 (1963)", "bib"),
    "sudarshan": ("Sudarshan, PRL 10, 277 (1963)", "bib"),
    "mandel79": ("Mandel, Opt. Lett. 4, 205 (1979)", "bib"),
    "kdm": ("Kimble, Dagenais, Mandel, PRL 39, 691 (1977)", "bib"),
    "ksbk": ("Kim, Son, Buzek, Knight, PRA 65, 032323 (2002)", "abstract"),
    "acr": ("Asboth, Calsamiglia, Ritsch, PRL 94, 173602 (2005)", "abstract"),
    "hom": ("Hong, Ou, Mandel, PRL 59, 2044 (1987)", "bib"),
    "mandel83": ("Mandel, PRA 28, 929 (1983)", "bib"),
    "ocb": ("Oreshkov, Costa, Brukner, Nat. Commun. 3, 1092 (2012)", "abstract"),
    "cdpv": ("Chiribella, D'Ariano, Perinotti, Valiron, PRA 88, 022318 (2013)", "abstract"),
    "abc": ("Araujo, Branciard, Costa, Feix, Giarmatzi, Brukner, NJP 17, 102001 (2015)", "abstract"),
    "chir": ("Chiribella, PRA 86, 040301 (2012)", "abstract"),
    "bong": ("Bong et al., Nat. Phys. 16, 1199 (2020)", "abstract"),
    "brukner": ("Brukner, Entropy 20, 350 (2018)", "abstract"),
    "my": ("Mayers, Yao, Quantum Inf. Comput. 4, 273 (2004)", "abstract"),
    "cgs": ("Coladangelo, Goh, Scarani, Nat. Commun. 8, 15485 (2017)", "abstract"),
    "sb": ("Supic, Bowles, Quantum 4, 337 (2020)", "abstract"),
    "mmg": ("McKague, Mosca, Gisin, PRL 102, 020505 (2009)", "abstract"),
    "brs07": ("Bartlett, Rudolph, Spekkens, Rev. Mod. Phys. 79, 555 (2007)", "abstract"),
    "landauer": ("Landauer, IBM J. Res. Dev. 5, 183 (1961)", "bib"),
    "rw": ("Reeb, Wolf, NJP 16, 103011 (2014)", "abstract"),
    "delrio": ("del Rio, Aberg, Renner, Dahlsten, Vedral, Nature 474, 61 (2011)", "abstract"),
    "jarz": ("Jarzynski, PRL 78, 2690 (1997)", "abstract"),
    "tlh": ("Talkner, Lutz, Hanggi, PRE 75, 050102 (2007)", "abstract"),
    "ms": ("Misra, Sudarshan, J. Math. Phys. 18, 756 (1977)", "bib"),
    "itano": ("Itano, Heinzen, Bollinger, Wineland, PRA 41, 2295 (1990)", "bib"),
    "berry": ("Berry, Proc. R. Soc. Lond. A 392, 45 (1984)", "bib"),
    "ab59": ("Aharonov, Bohm, Phys. Rev. 115, 485 (1959)", "bib"),
    "muksim": ("Mukunda, Simon, Ann. Phys. 228, 205 (1993)", "bib"),
    "bargmann": ("Bargmann, J. Math. Phys. 5, 862 (1964)", "bib"),
    "wagner": ("Wagner et al., Quantum Sci. Technol. 9, 015030 (2024)", "abstract"),
    "jp": ("Jonathan, Plenio, PRL 83, 3566 (1999)", "abstract"),
    "vdh": ("van Dam, Hayden, PRA 67, 060302 (2003)", "abstract"),
    "aberg": ("Aberg, PRL 113, 150402 (2014)", "abstract"),
    "lm": ("Lostaglio, Muller, PRL 123, 020403 (2019)", "abstract"),
    "griffiths": ("Griffiths, J. Stat. Phys. 36, 219 (1984)", "bib"),
    "gmh": ("Gell-Mann, Hartle, PRD 47, 3345 (1993)", "abstract"),
    "gp": ("Goldstein, Page, PRL 74, 3715 (1995)", "abstract"),
    "sorkin": ("Sorkin, Mod. Phys. Lett. A 9, 3119 (1994)", "abstract"),
    "lg": ("Leggett, Garg, PRL 54, 857 (1985)", "bib"),
    "hw": ("Heinosaari, Wolf, J. Math. Phys. 51, 092201 (2010)", "abstract"),
    # part C: state sub-clusters (the first seven are references of v2.6 edges, checked again here)
    "wjd": ("Wiseman, Jones, Doherty, PRL 98, 140402 (2007)", "abstract"),
    "quintino": ("Quintino et al., PRA 92, 032107 (2015)", "abstract"),
    "gisin": ("Gisin, Phys. Lett. A 154, 201 (1991)", "bib"),
    "pr92": ("Popescu, Rohrlich, Phys. Lett. A 166, 293 (1992)", "bib"),
    "veitch12": ("Veitch, Ferrie, Gross, Emerson, NJP 14, 113011 (2012)", "abstract"),
    "howard": ("Howard, Wallman, Veitch, Emerson, Nature 510, 351 (2014)", "abstract"),
    "hudson": ("Hudson, Rep. Math. Phys. 6, 249 (1974)", "bib"),
    "hein": ("Hein, Eisert, Briegel, PRA 69, 062311 (2004)", "abstract"),
    "pl17": ("Perarnau-Llobet et al., PRL 118, 070601 (2017)", "abstract"),
    "lost18": ("Lostaglio, PRL 120, 040602 (2018)", "abstract"),
    "vaidman12": ("Vaidman, PRA 86, 040101 (2012)", "abstract"),
    "mv20": ("Marletto, Vedral, PRL 125, 040401 (2020)", "abstract"),
}
SHORT = {k: v[0].split(", ")[0] + (" et al." if v[0].count(", ") > 4 and "et al." not in v[0] else "") for k, v in REFS.items()}
for _k, _v in REFS.items():                       # "Author[, Author] year"
    _parts = _v[0].split(", ")
    _names = [p for p in _parts if p and p[0].isalpha() and not any(ch.isdigit() for ch in p) and len(p.split()) <= 2
              and p.split()[0] not in ("PRL", "PRA", "PRD", "PRE", "NJP", "EPTCS", "Science", "Nature", "Quantum", "Entropy", "Phys.", "Nat.", "Am.", "Proc.", "J.", "Opt.", "IBM", "Ann.", "Rev.")]
    _yr = _v[0].rsplit("(", 1)[-1].rstrip(")")
    SHORT[_k] = (", ".join(_names[:2]) + (" et al." if len(_names) > 2 else "") if _names else _parts[0]) + " " + _yr
LEVEL_WORD = R5.LEVEL_WORD
NO_NUMERIC = {"AU1", "AU23", "AU24", "AU31", "AU42", "AU44", "AU47", "T11", "Q14", "AU62", "AU63", "AU75", "AU76", "AU77", "AU78", "AU79", "AU80", "AU83"}       # proofs by one line of algebra or by composition only


def cite(*keys):
    return [REFS[k][0] for k in keys]


def check_of(status, keys, proof=False, note="", id=""):
    parts = []
    if status == "definition":
        parts.append("Definition")
    if proof or status == "derived":
        parts.append("Proof with the record" + ("" if id in NO_NUMERIC else ", evaluated numerically in tools/check_round6.py"))
    for lvl in ("text", "abstract", "bib"):
        ks = [k for k in keys if REFS[k][1] == lvl]
        if ks:
            parts.append(LEVEL_WORD[lvl].capitalize() + ": " + "; ".join(SHORT[k] for k in ks))
    if note:
        parts.append(note)
    return ". ".join(parts) + ("." if parts else "")


SCOPE_TOKENS = {
    "fidelity-bench": "teleportation judged by the average fidelity against the classical value 2/(d+1)",
    "fulldata-bench": "teleportation judged by all the data of the experiment (Cavalcanti, Skrzypczyk, Supic)",
    "fin-ref": "the reference system (coherence reservoir) has finite dimension",
    "inf-ref": "the reference system has infinite dimension",
}
INCOMPATIBLE = [("fidelity-bench", "fulldata-bench"), ("fin-ref", "inf-ref")]

# ----------------------------------------------------------------------------- nodes
def _n(id, type, label, d, s=None):
    n = {"id": id, "type": type, "label": label, "def": d}
    if s:
        n["s"] = s
    return n


NODES = [
    _n("ax-lf", "axiom", "Local friendliness", "Three assumptions together: absoluteness of observed events (an observed outcome is a single fact for all observers), locality, and freedom of choice. Weaker than the assumptions of Bell's theorem (Bong et al.)."),
    _n("ax-ssr", "axiom", "Superselection rule (no shared reference frame)", "For a symmetry group G, parties that share no reference frame for G can only prepare G-invariant states and perform G-covariant operations; formally a superselection rule for G. A state that is not invariant is a reference frame of bounded size (Bartlett, Rudolph, Spekkens)."),
    _n("ax-landauer", "axiom", "Landauer bound", "Lowering the entropy of a system by Delta S in contact with a reservoir at temperature T dissipates at least kT Delta S of heat into the reservoir; erasing one bit costs at least kT ln 2."),
    _n("ax-fluct", "axiom", "Fluctuation theorem (Jarzynski equality)", "For a system that starts in a Gibbs state and is driven, <exp(-beta W)> = exp(-beta Delta F): the statistics of work fix the free-energy difference. Quantum form: W defined by the two-point energy measurement scheme."),
    _n("ax-consist", "axiom", "Consistency of histories", "A family of histories with class operators C_alpha is consistent when Re Tr(C_alpha rho C_beta^dagger) = 0 for different members: probabilities are then additive under coarse-graining of the family (Griffiths; Gell-Mann, Hartle)."),
    _n("s-pcl", "state", "P-classical states", "States of light whose Glauber-Sudarshan P function is a probability density: mixtures of coherent states. Thermal and coherent states.", "P-cl"),
    _n("s-pneg", "state", "P-nonclassical states", "States of light with no nonnegative P function: Fock states, squeezed states, cat states. Nonclassicality in the sense of quantum optics.", "P-ncl"),
    _n("p-linopt", "process", "Passive linear optics", "Beam splitters and phase shifters: unitaries that mix the mode operators linearly without squeezing. They map coherent states to coherent states.", "LinOpt"),
    _n("p-switch", "process", "Processes without definite causal order", "Higher-order processes that are not mixtures of processes with a fixed order of the parties: the quantum switch, in which a control qubit decides the order of two operations, and the other causally nonseparable process matrices.", "Switch"),
    _n("w-eur", "witness", "Entropic uncertainty bound", "H(A) + H(B) >= -2 log c with c the largest overlap between eigenvectors of the two sharp observables (Maassen, Uffink): nontrivial when they share no eigenvector. With a quantum memory M the bound gains the term H(S|M) (Berta et al.).", "EUR"),
    _n("w-mandel", "witness", "Photon-counting witness (Mandel Q, g2)", "Q = (Var n - <n>)/<n> < 0 (sub-Poissonian) or g2(0) < 1 (antibunching) in photon counting.", "Mandel"),
    _n("w-causal", "witness", "Causal witness", "A Hermitian operator whose expectation is nonnegative on every causally separable process and negative on a given causally nonseparable one (Araujo et al.).", "CausalW"),
    _n("e-uncert", "effect", "Preparation uncertainty", "No state makes two observables jointly sharp: the spreads of their outcome distributions obey a state-independent lower bound (variance or entropic form)."),
    _n("e-munc", "effect", "Measurement uncertainty (error-disturbance)", "Every approximate joint measurement of two observables has errors that cannot both vanish; measuring one disturbs the other. Heisenberg's error-disturbance relation in the form proved by Busch, Lahti and Werner."),
    _n("e-logic", "effect", "Logical nonlocality (Hardy-type)", "A proof of nonlocality that uses only which outcomes are possible and which are impossible, with no inequality: Hardy's argument. 'Possibilistic' or 'logical' contextuality in the hierarchy of Abramsky and Brandenburger."),
    _n("e-ghz", "effect", "All-versus-nothing nonlocality (GHZ)", "A proof in which every assignment of local values contradicts a perfect correlation: the Greenberger-Horne-Zeilinger argument. 'Strong' contextuality in the hierarchy of Abramsky and Brandenburger."),
    _n("e-monog", "effect", "Monogamy of correlations", "A system that is strongly correlated with a second one cannot be equally correlated with a third: trade-off for entanglement (Coffman, Kundu, Wootters) and for Bell-inequality violations (Toner)."),
    _n("e-pps", "effect", "Logical pre- and post-selection paradoxes", "For a system pre-selected and post-selected in suitable states, the Aharonov-Bergmann-Lebowitz rule gives probability 1 to each of two exclusive outcomes of alternative intermediate measurements: the three-box paradox."),
    _n("e-subpois", "effect", "Sub-Poissonian statistics and antibunching", "Photon-number fluctuations below the Poisson level, or a second-order coherence g2(0) below 1."),
    _n("e-hom", "effect", "Hong-Ou-Mandel interference", "Two indistinguishable photons entering a balanced beam splitter by different ports leave together: the coincidence rate drops to zero, below the value 1/2 of the maximum that classical fields allow."),
    _n("e-cnonsep", "effect", "Causal nonseparability", "A process that cannot be written as a mixture of processes in which the parties act in a definite order."),
    _n("e-cineq", "effect", "Causal-inequality violation", "Correlations between parties with closed laboratories that no definite or mixed causal order can produce: a device-independent form of indefinite causal order."),
    _n("e-friend", "effect", "Local-friendliness violation", "In an extended Wigner's-friend scenario with two entangled systems, each measured by an observer who is in turn measured, the correlations violate the inequalities that follow from local friendliness."),
    _n("e-zeno", "effect", "Quantum Zeno effect", "Frequent measurements whose outcomes are not used slow down or freeze the evolution of a system."),
    _n("e-geom", "effect", "Geometric phase", "A phase that depends only on the path of the state in ray space: the Pancharatnam phase of a sequence of states and the Berry phase of a cyclic adiabatic evolution. For a geodesic triangle it is minus the argument of the three-vertex Bargmann invariant."),
    _n("e-ab", "effect", "Aharonov-Bohm effect", "The interference pattern of a charged particle shifts with the magnetic flux enclosed by its two paths, although the field vanishes on both."),
    _n("s-steerable", "state", "Steerable states", "Bipartite states with which steering can be demonstrated: for some set of measurements on one side, the conditional states of the other side have no local-hidden-state model (Wiseman, Jones, Doherty).", "Steer"),
    _n("s-bellnl", "state", "Bell-nonlocal states", "States that violate some Bell inequality for suitable local measurements on a single copy, without pre-processing.", "Bell-NL"),
    _n("s-pureent", "state", "Pure entangled states", "Pure states of a composite system that are not product states.", "PureEnt"),
    _n("s-graph", "state", "Graph states (connected graphs)", "Pure qubit stabilizer states defined by a connected graph with two or more vertices: one qubit per vertex prepared in |+>, a controlled-Z gate for every edge. Cluster states are graph states; a GHZ state is one up to local Clifford operations.", "Graph"),
    _n("s-boundmagic", "state", "Bound magic states", "States outside the stabilizer polytope whose discrete Wigner function is nonnegative, in odd dimension: magic that stabilizer operations cannot distil (Veitch et al.).", "BndMagic"),
    _n("s-cohst", "state", "Coherent states of light", "Displaced vacuum states of a field mode: eigenstates of the annihilation operator. The pure P-classical states.", "CohSt"),
    _n("s-squeezed", "state", "Squeezed states", "Gaussian states of light with a quadrature variance below the vacuum value.", "Sqz"),
    _n("s-fock", "state", "Fock states (n ≥ 1)", "States with a definite number n ≥ 1 of photons in a mode.", "Fock"),
    _n("t-teleport", "task", "Teleportation", "Transfer of an unknown state by shared entanglement, local operations and classical communication, better than any strategy without entanglement."),
    _n("t-dense", "task", "Dense coding", "Sending two bits by one qubit, using a shared entangled pair."),
    _n("t-selftest", "task", "Self-testing", "Inferring the state and the measurements of uncharacterised devices, up to local isometries, from the observed correlations alone."),
    _n("t-chdisc", "task", "Discrimination of no-signalling channels", "Telling apart two bipartite channels that no circuit with a fixed order of the parties can distinguish perfectly."),
    _n("t-erase", "task", "Erasure with a net gain of work", "Resetting a system to a pure state while extracting work, made possible by a memory that holds quantum side information about it."),
    _n("t-catalysis", "task", "Catalytic conversion", "A transformation that the allowed operations cannot perform becomes possible with an auxiliary system that is returned unchanged."),
    _n("t-embezzle", "task", "Embezzlement of entanglement", "Producing an entangled pair by local operations alone from a shared catalyst that is left almost unchanged."),
    _n("t-bcast", "task", "Broadcasting of coherence", "Creating coherence (asymmetry) in a second system by covariant operations while the reference system keeps its state."),
]

# ----------------------------------------------------------------------------- binary edges
E = []


def edge(id, source, target, kind, status, statement, refs, reading, cond, proof=False, extra=(), note=""):
    E.append({"id": id, "source": source, "target": target, "kind": kind, "status": status, "statement": statement,
              "refs": cite(*refs) + list(extra), "check": check_of(status, refs, proof, note, id), "round": ROUND, "_r": reading, "_c": cond, "_x": list(extra)})


# --- uncertainty ---
edge("AU1", "e-uncert", "e-incomp", "implies", "theorem",
     "For two sharp observables the Maassen-Uffink bound H(A) + H(B) >= -2 log c is nontrivial iff c < 1, i.e. iff they have no common eigenvector. Then they do not commute, hence are incompatible.",
     ["mu"], "A state-independent uncertainty relation between two sharp observables implies that they are incompatible.", "Sharp observables.", proof=True)
edge("AU2", "e-incomp", "e-uncert", "not_implies", "counterexample",
     "Non-commuting sharp observables can share an eigenvector: in dimension 3, A = diag(1, 2, 3) and B = 1 + sigma_x on the last two levels. The common eigenstate has no uncertainty in either, and the state-independent entropic bound is trivial (c = 1).",
     [], "Incompatible observables need not obey a state-independent uncertainty relation: they may share an eigenvector.", "State-independent form of the relation.", proof=True)
edge("AU3", "w-eur", "e-uncert", "pairs", "definition",
     "The entropic bound is the witness of preparation uncertainty for two sharp observables.",
     ["mu"], "The entropic uncertainty bound detects preparation uncertainty.", "Sharp observables; Shannon entropies of the two outcome distributions.")
edge("AU4", "e-munc", "e-incomp", "equiv", "definition",
     "Two observables can be measured jointly with vanishing errors iff they are jointly measurable; for an incompatible pair the errors of every approximate joint measurement are bounded below, with a relation of Heisenberg form for position and momentum (Busch, Lahti, Werner). Measurement uncertainty is incompatibility in quantitative form. With PS9 it gives the disturbance half: e-munc implies signalling in time.",
     ["blw", "hw"], "Measurement uncertainty and incompatibility are the same property, the first in quantitative form.", "Error measures that vanish only for an exact joint measurement.")
edge("AU5", "e-uncert", "e-ctx", "not_implies", "counterexample",
     "Preparation uncertainty does not imply contextuality: in epistricted theories the uncertainty relation is the epistemic restriction itself (Liouville mechanics with the restriction gives Gaussian quantum mechanics; the knowledge-balance principle of the toy theory), and these theories are noncontextual (AU45).",
     ["brs", "spekkens07"], "Uncertainty relations occur in noncontextual theories.", "Epistricted theories.")
edge("AU6", "m-spekkens", "e-uncert", "implies", "theorem",
     "The epistricted theories have preparation uncertainty by construction: no epistemic state is sharp for two conjugate variables.",
     ["spekkens07", "brs"], "The toy theory and the other epistricted theories show preparation uncertainty.", "By construction.")
edge("AU7", "m-gaussian", "e-uncert", "implies", "theorem",
     "Gaussian quantum mechanics obeys the Heisenberg relation for conjugate quadratures; as an epistricted theory it is that restriction applied to Liouville mechanics.",
     ["brs"], "Gaussian quantum mechanics shows preparation uncertainty.", "Conjugate quadratures.")
# --- GHZ and Hardy ---
edge("AU8", "e-ghz", "e-logic", "implies", "theorem",
     "Hierarchy of Abramsky and Brandenburger: strong contextuality (no global assignment consistent with the support at all) implies logical contextuality (some possible local section extends to no global one). The GHZ model is strongly contextual.",
     ["ab", "ghsz", "mermin_a"], "An all-versus-nothing argument is in particular a logical proof of nonlocality.", "Sheaf-theoretic definitions.")
edge("AU9", "e-logic", "e-bell", "implies", "theorem",
     "Logical contextuality implies probabilistic contextuality: a model with a Hardy-type argument violates some Bell inequality.",
     ["ab", "hardy"], "A logical proof of nonlocality implies the violation of a Bell inequality.", "Bell scenario.")
edge("AU10", "e-bell", "e-logic", "not_implies", "theorem",
     "The hierarchy is proper: the Bell model (CHSH statistics of the maximally entangled two-qubit state) is contextual and not logically contextual. Hardy's argument works for almost all entangled pure two-qubit states, the maximally entangled one excepted.",
     ["ab", "hardy"], "A Bell-inequality violation does not always come with a logical proof.", "Example: maximally entangled two-qubit state.")
edge("AU11", "e-logic", "e-ghz", "not_implies", "theorem",
     "The hierarchy is proper: the Hardy model is logically and not strongly contextual.",
     ["ab"], "A logical proof of nonlocality need not be all-versus-nothing.", "Example: Hardy model.")
edge("AU12", "m-stab-even", "e-ghz", "implies", "theorem",
     "The GHZ state is a stabilizer state and the argument uses the Pauli observables X and Y: three parties, the products XYY, YXY, YYX equal +1 and XXX equals -1 on the state, whereas local values give the product +1.",
     ["ghsz", "mermin_a"], "The qubit stabilizer subtheory contains the GHZ argument.", "Three or more qubits.", proof=True)
edge("AU13", "m-stab-even", "e-ks", "implies", "theorem",
     "The Peres-Mermin square is built from two-qubit Pauli observables: the products along the rows and two columns are +1 and along the third column -1, so no noncontextual value assignment exists (recorded inside C6, here as an edge of its own).",
     ["mermin_b"], "The qubit stabilizer subtheory is Kochen-Specker contextual, independently of the state.", "Two or more qubits.", proof=True)
edge("AU14", "e-pr", "e-bell", "implies", "definition",
     "Superquantum correlations exceed the Tsirelson bound of a Bell functional, hence its local bound.",
     [], "Superquantum correlations are in particular Bell-inequality violations.", "Definition.", extra=["refs of E7 (v2.6)"])
# --- monogamy ---
edge("AU15", "s-ent", "e-monog", "implies", "theorem",
     "For three qubits the tangle obeys tau(A:B) + tau(A:C) <= tau(A:BC): entanglement of A with B limits its entanglement with C.",
     ["ckw"], "Entanglement is monogamous.", "Proved for three qubits in the cited paper.")
edge("AU16", "m-spekkens", "e-monog", "implies", "theorem",
     "The toy theory reproduces the monogamy of pure entanglement.",
     ["spekkens07"], "The toy theory shows monogamy of correlations.", "Listed among the phenomena reproduced by the toy theory.")
# --- teleportation and dense coding ---
edge("AU17", "m-spekkens", "t-teleport", "enables", "theorem",
     "The toy theory has an analogue of teleportation.",
     ["spekkens07"], "Teleportation exists in the toy theory: it is not a signature of contextuality.", "Analogue within the toy theory.")
edge("AU18", "m-spekkens", "t-dense", "enables", "theorem",
     "The toy theory has an analogue of dense coding.",
     ["spekkens07"], "Dense coding exists in the toy theory: it is not a signature of contextuality.", "Analogue within the toy theory.")
# --- pre- and post-selection ---
edge("AU19", "e-pps", "e-ctx", "implies", "theorem",
     "The strong-measurement version of a logical pre- and post-selection paradox is a direct manifestation of contextuality. The proof needs the Lüders update for the intermediate measurements, nonorthogonal pre- and post-selection and probabilities 0 and 1.",
     ["pl15"], "A logical pre- and post-selection paradox is a proof of contextuality.", "Lüders update; nonorthogonal pre- and post-selected states; probabilities 0 or 1.")
edge("AU20", "e-pps", "e-ksdep", "implies", "theorem",
     "For every paradox in which all pre- and post-selected probabilities are 0 or 1 and the two states are nonorthogonal there is an associated Kochen-Specker-type proof, obtained by treating the pre-selection, the post-selection and the alternative intermediate measurements as measurements at one time. The paradox itself has an explanation by measurement disturbance.",
     ["ls05"], "Every logical pre- and post-selection paradox has an associated Kochen-Specker-type proof.", "Probabilities 0 or 1; nonorthogonal pre- and post-selected states.")
edge("AU21", "e-pps", "e-weak", "implies", "derived",
     "If the rule of Aharonov, Bergmann and Lebowitz gives probability 1 to a projector P, the weak value of P is 1 (Aharonov, Vaidman). In a logical paradox two exclusive projectors P_A, P_B both have probability 1; weak values are additive and P_A + P_B + P_C = 1, so the weak value of P_C is -1: anomalous. Three-box paradox: weak values 1, 1, -1.",
     ["av", "abl", "pl15"], "A logical pre- and post-selection paradox comes with an anomalous weak value.", "Projective intermediate measurements.")
# --- quantum optics ---
edge("AU22", "s-wneg", "s-pneg", "subset", "theorem",
     "The Wigner function is the P function convolved with a Gaussian; a nonnegative P function gives a nonnegative Wigner function. Wigner-negative states are P-nonclassical.",
     ["glauber", "sudarshan"], "Wigner-negative states of light are P-nonclassical.", "Continuous variables.")
edge("AU23", "s-pcl", "s-sep", "subset", "derived",
     "A multimode P-classical state is a mixture of products of coherent states, one factor per mode, hence separable with respect to every partition of the modes.",
     ["glauber"], "P-classical states of several modes are separable.", "Continuous variables; modes as subsystems.")
edge("AU24", "s-ent", "s-pneg", "subset", "derived",
     "Contrapositive of AU23: an entangled state of several modes has no nonnegative P function.",
     ["glauber"], "Entangled states of light are P-nonclassical.", "Continuous variables; modes as subsystems.")
edge("AU25", "s-thermal", "s-pcl", "subset", "theorem",
     "The P function of a thermal state of a mode is a Gaussian probability density.",
     ["glauber"], "Thermal states of light are P-classical.", "Continuous variables; free field mode.")
edge("AU26", "s-pneg", "s-wneg", "not_implies", "counterexample",
     "Squeezed vacuum is Gaussian, so its Wigner function is positive, and it has a quadrature variance below the vacuum value, which no mixture of coherent states has.",
     ["glauber"], "P-nonclassical states need not be Wigner-negative: squeezed states.", "Example: squeezed vacuum.", proof=True)
edge("AU27", "p-linopt", "p-gaussU", "subset", "definition",
     "Passive linear optics is the subgroup of the Gaussian unitaries without squeezing and displacement.",
     [], "Passive linear optics is a sub-cluster of the Gaussian operations.", "Definition.")
edge("AU28", "w-mandel", "e-subpois", "pairs", "definition",
     "Mandel's Q parameter and g2(0) are the witnesses of sub-Poissonian statistics and antibunching.",
     ["mandel79", "kdm"], "The photon-counting witness detects sub-Poissonian statistics and antibunching.", "Photon counting on one mode.")
edge("AU29", "s-pneg", "e-subpois", "necessary", "theorem",
     "For a mixture of coherent states the photon-number distribution is a mixture of Poisson distributions: Q >= 0 and g2(0) >= 1. Sub-Poissonian statistics and antibunching need a P-nonclassical state. Not sufficient as it stands: squeezed vacuum is super-Poissonian.",
     ["mandel79", "kdm", "glauber"], "Sub-Poissonian light and antibunched light are P-nonclassical.", "One mode; photon counting.")
edge("AU30", "s-pneg", "e-hom", "necessary", "theorem",
     "For classical fields, i.e. P-classical inputs, the drop of the coincidence rate at a balanced beam splitter is at most one half of the rate for distinguishable inputs; the full drop needs single-photon inputs.",
     ["hom", "mandel83"], "Hong-Ou-Mandel interference beyond visibility 1/2 needs P-nonclassical light.", "Independent inputs with random relative phase.", proof=True)
edge("AU31", "e-hom", "e-interf2", "implies", "derived",
     "The two alternatives 'both photons transmitted' and 'both reflected' lead to the same final state with amplitudes t^2 and r^2 = -t^2 for a balanced beam splitter: they cancel. Hong-Ou-Mandel interference is second-order interference between two two-photon alternatives.",
     ["hom"], "Hong-Ou-Mandel interference is a case of two-path interference, between two-photon alternatives.", "Indistinguishable photons.")
# --- indefinite causal order ---
edge("AU32", "e-cineq", "e-cnonsep", "implies", "theorem",
     "Causally separable processes satisfy every causal inequality; a violation therefore certifies causal nonseparability.",
     ["ocb", "abc"], "A causal-inequality violation implies causal nonseparability.", "Process-matrix framework.")
edge("AU33", "e-cnonsep", "e-cineq", "not_implies", "theorem",
     "The quantum switch is causally nonseparable and violates no causal inequality.",
     ["abc"], "Causal nonseparability does not imply a causal-inequality violation: the quantum switch.", "Example: quantum switch.")
edge("AU34", "w-causal", "e-cnonsep", "pairs", "definition",
     "A causal witness detects the causal nonseparability of a process.",
     ["abc"], "Causal witnesses detect causal nonseparability.", "Trusted local operations.")
# --- Wigner's friend ---
edge("AU35", "ax-lf", "e-friend", "forbids", "theorem",
     "If quantum evolution is controllable on the scale of an observer, then absoluteness of observed events, locality and freedom of choice cannot all hold: the local-friendliness inequalities, which follow from the three, are violated by quantum correlations.",
     ["bong", "brukner"], "Local friendliness rules out the correlations of the extended Wigner's-friend scenario.", "The friend's measurement must be reversible by the superobserver.")
edge("AU36", "e-friend", "e-bell", "implies", "theorem",
     "The local-friendliness assumptions are weaker than those of Bell's theorem, so correlations that satisfy every Bell inequality satisfy the local-friendliness inequalities; a violation of the latter is a Bell violation in the same scenario.",
     ["bong"], "A local-friendliness violation is in particular a Bell-inequality violation.", "Same scenario. That the assumptions are weaker is stated in the body of the cited paper, used here from memory.")
edge("AU37", "e-bell", "e-friend", "not_implies", "theorem",
     "The violation of Bell-type inequalities in such scenarios is not in general sufficient to contradict local friendliness.",
     ["bong"], "A Bell-inequality violation does not imply a local-friendliness violation.", "Extended Wigner's-friend scenario.")
edge("AU38", "m-quantum", "ax-lf", "forbids", "theorem",
     "Quantum theory applied to the observers violates local friendliness.",
     ["bong", "brukner"], "Quantum theory, applied to observers, contradicts local friendliness.", "Unitary quantum theory on the scale of an observer.")
# --- self-testing ---
edge("AU39", "e-bell", "t-selftest", "necessary", "theorem",
     "Correlations with a local hidden-variable model are produced by separable states and commuting measurements as well, so they certify nothing: self-testing needs Bell-nonlocal correlations.",
     ["sb", "my"], "Self-testing needs a Bell-inequality violation.", "Standard device-independent setting.")
edge("AU40", "t-selftest", "ax-complex", "not_implies", "theorem",
     "The correlations of any multipartite quantum experiment, local evolution included, can be reproduced with states and operators on a real Hilbert space: self-testing in a standard Bell scenario cannot certify complex amplitudes. Networks can (D6).",
     ["mmg"], "Self-testing in a standard Bell scenario does not certify complex amplitudes.", "Standard Bell scenario; larger local dimension allowed.")
edge("AU41", "m-realqm", "e-bell", "implies", "theorem",
     "Real quantum theory violates Bell inequalities: the CHSH value 2 sqrt 2 is reached with a real state and real observables (sigma_x, sigma_z and their rotations in the plane). D6 concerns network scenarios only.",
     ["mmg"], "Real quantum theory violates Bell inequalities in the standard scenario.", "Standard Bell scenario.", proof=True)
# --- Zeno ---
edge("AU42", "e-zeno", "e-ltp", "implies", "derived",
     "The Zeno effect is a change of the final statistics caused by intermediate measurements whose outcomes are discarded: by definition a violation of no-signalling in time for the sequence.",
     ["ms"], "The Zeno effect is a case of signalling in time.", "Definition of the two effects.")
# --- geometric phase ---
edge("AU43", "e-ab", "e-geom", "implies", "theorem",
     "The Aharonov-Bohm phase is a geometric phase factor for the transport of the system around the flux line (Berry).",
     ["berry", "ab59"], "The Aharonov-Bohm effect is a case of the geometric phase.", "Statement of the abstract of the cited paper, used from memory.")
edge("AU44", "e-geom", "e-interf2", "implies", "derived",
     "A geometric phase is a relative phase between two alternatives and is observed as a shift of their interference pattern.",
     ["berry"], "A geometric phase is observed through two-path interference.", "Observability of a relative phase.")
edge("AU45", "m-spekkens", "e-ctx", "forbids", "theorem",
     "Epistricted theories are noncontextual by construction: preparations are probability distributions on a phase space, measurements are response functions, and operationally equivalent procedures get the same representation.",
     ["spekkens07", "brs"], "The toy theory and the other epistricted theories are noncontextual.", "By construction.")
edge("AU46", "e-kd", "e-geom", "equiv", "derived",
     "For a pure state psi and rank-one projectors, the Kirkwood-Dirac entry Q(a, b) = <b|a><a|psi><psi|b> is the three-vertex Bargmann invariant of (psi, a, b); its argument is minus the geometric phase of the geodesic triangle through the three rays (Mukunda, Simon). The entry is non-real iff that phase differs from 0 and pi, and negative iff it equals pi. Weak values and Kirkwood-Dirac distributions as functions of Bargmann invariants: Wagner et al.",
     ["muksim", "bargmann", "wagner"], "For pure states, a nonpositive Kirkwood-Dirac entry is a nonzero geometric phase of the triangle formed by the state and the two basis vectors.", "Pure states; rank-one projectors; geodesic triangles.")
edge("AU47", "ax-complex", "e-geom", "necessary", "derived",
     "With real amplitudes every Bargmann invariant is real, so the geometric phase of a geodesic polygon is 0 or pi: other values need complex amplitudes (compare W9).",
     ["bargmann"], "Geometric phases other than 0 and pi need complex amplitudes.", "Geodesic polygons.")
edge("AU48", "e-geom", "e-ctx", "open", "open",
     "Is a geometric phase evidence of contextuality? The Pancharatnam phase occurs in classical polarization optics; whether a noncontextual model reproduces three-vertex phases other than 0 and pi for a given fragment is not charted. No reference for the classical phase was checked in this round.",
     [], "Open: whether a geometric phase certifies contextuality.", "Not charted.", note="Open question: nothing is asserted")
# --- consistent histories ---
edge("AU49", "ax-consist", "ax-sumrule", "implies", "definition",
     "Within a consistent family the probabilities of histories are additive under coarse-graining: the consistency conditions are that requirement.",
     ["griffiths", "gmh"], "Inside a consistent family of histories the classical sum rule holds.", "Within one family; different consistent families cannot be combined.")
edge("AU50", "ax-consist", "e-lg", "forbids", "derived",
     "Tr(C_alpha rho) = sum over beta of Tr(C_alpha rho C_beta^dagger), because the class operators sum to the identity. If the family is consistent, Re Tr(C_alpha rho) = Tr(C_alpha rho C_alpha^dagger) >= 0: the real part of the sequence Kirkwood-Dirac distribution is the probability distribution of the histories (linear positivity, Goldstein and Page). By the argument of PS34 every Leggett-Garg inequality built from the family holds.",
     ["gp", "griffiths"], "A consistent family of histories violates no Leggett-Garg inequality.", "Three-time histories of a two-valued quantity; sharp measurements.")
edge("AU51", "ax-decoh", "ax-consist", "implies", "partial",
     "Decoherence by an environment makes suitably coarse-grained sets of histories decohere, approximately.",
     ["gmh"], "Decoherence produces consistent sets of histories.", "Approximate, for sufficiently coarse-grained quasiclassical variables.")
# --- models: sub-theories, and rows that the incidence table uses ---
edge("AU52", "m-gaussian", "m-quantum", "subset", "definition",
     "Gaussian quantum mechanics is the sub-theory of quantum theory with Gaussian states, Gaussian operations and quadrature measurements.",
     [], "Gaussian quantum mechanics is a sub-theory of quantum theory.", "Definition.")
edge("AU53", "m-stab-odd", "m-quantum", "subset", "definition",
     "The stabilizer subtheory in odd dimension is a sub-theory of quantum theory.",
     [], "The odd-dimensional stabilizer subtheory is a sub-theory of quantum theory.", "Definition.")
edge("AU54", "m-stab-even", "m-quantum", "subset", "definition",
     "The qubit stabilizer subtheory is a sub-theory of quantum theory.",
     [], "The qubit stabilizer subtheory is a sub-theory of quantum theory.", "Definition.")
edge("AU55", "m-gaussian", "m-spekkens", "subset", "theorem",
     "Gaussian quantum mechanics is the epistricted theory obtained from Liouville mechanics.",
     ["brs"], "Gaussian quantum mechanics is one of the epistricted theories.", "The node 'Spekkens toy / epistricted theories' is read as the family of epistricted theories; its v2.6 definition names the discrete case, and Gaussian quantum mechanics is the continuous member.")
edge("AU56", "m-stab-odd", "m-spekkens", "subset", "theorem",
     "The stabilizer subtheory in odd prime dimension is the epistricted theory of the corresponding discrete phase space; for bits the epistricted theory is the toy theory, which is not the qubit stabilizer subtheory.",
     ["sqq"], "The odd-dimensional stabilizer subtheory is one of the epistricted theories.", "Odd prime dimension. Content of the cited text used from memory.")
edge("AU57", "m-quantum", "e-interf3", "forbids", "theorem",
     "Quantum theory has no third-order interference (E9 and L9, here as a row of the model).",
     ["sorkin"], "Quantum theory shows no higher-order interference.", "Born rule; blocking represented by projection.", extra=["refs of E9 (v2.6)"])
edge("AU58", "m-quantum", "e-lg", "implies", "theorem",
     "Quantum theory violates the Leggett-Garg inequalities (K31, PS31, here as a row of the model).",
     ["lg"], "Quantum theory shows Leggett-Garg violations.", "Sharp measurements with Lüders update.")

# --- found by the exploration of the families (see the note of the round, section on candidates) ---
edge("AU59", "w-steer", "w-entw", "subset", "theorem",
     "A steering inequality is satisfied by every separable state, so its violation, evaluated with trusted devices on both sides, is the violation of an entanglement witness: wherever the steering test fires, an entanglement witness fires on the same data. Proposed by the exploration (the two witnesses fire on the same recorded tuples) and established by the hierarchy of B1.",
     [], "Whenever the steering test fires, an entanglement witness fires on the same data.", "Same data, trusted devices.", extra=["refs of B1 (v2.6)"],
     note="Follows from the hierarchy of B1 and the definitions of the two witnesses; the references are those of B1")
edge("AU60", "s-thermal", "s-stab", "not_implies", "counterexample",
     "A Gibbs state need not be a stabilizer mixture: for a qubit with H = -(sigma_x + sigma_y + sigma_z) the Gibbs state has the Bloch vector tanh(sqrt 3 beta) (1, 1, 1)/sqrt 3, which leaves the stabilizer octahedron |r_x| + |r_y| + |r_z| <= 1 when tanh(sqrt 3 beta) > 1/sqrt 3 (this is why thermal operations can create magic, U5 and T7). The exploration listed 'Gibbs is a special case of stabilizer' as unrefuted by the witness records; this edge records the counterexample.",
     [], "Gibbs states are not in general stabilizer mixtures.", "Example: one qubit, Hamiltonian along (1, 1, 1).", proof=True)
edge("AU61", "m-spekkens", "e-nojoint", "forbids", "theorem",
     "In an epistricted theory the outcome of every measurement is a function of the ontic state (a point of phase space), so all measurements on one preparation have a joint distribution: the distribution of the ontic state. At the level of witnesses this is K34 and K35.",
     ["spekkens07", "brs"], "In the epistricted theories compatible contexts always have a joint distribution.", "By construction.")

# --- part C: sub-clusters of the state layer ---
edge("AU62", "s-bellnl", "s-steerable", "subset", "theorem",
     "A local-hidden-state model is in particular a local-hidden-variable model. A state that violates a Bell inequality has no local-hidden-variable model, hence no local-hidden-state model: it is steerable. State-level form of B1.",
     ["wjd"], "Bell-nonlocal states are steerable.", "Bipartite states; for several parties with respect to a bipartition.", proof=True)
edge("AU63", "s-steerable", "s-ent", "subset", "theorem",
     "A separable state sum_k p_k rho_k x sigma_k has the local-hidden-state model with hidden states sigma_k, for every measurement on the first side. A steerable state is therefore entangled. State-level form of B1b.",
     ["wjd"], "Steerable states are entangled.", "Bipartite states.", proof=True)
edge("AU64", "s-ent", "s-steerable", "not_implies", "counterexample",
     "Steerable states are a strict subset of the entangled states: Werner states and isotropic states in a range of the mixing parameter are entangled and have a local-hidden-state model (Wiseman, Jones, Doherty, for projective measurements). The separation holds for general measurements (Quintino et al.).",
     ["wjd", "quintino"], "An entangled state need not be steerable.", "Examples: Werner states and isotropic states.")
edge("AU65", "s-steerable", "s-bellnl", "not_implies", "counterexample",
     "Steerable states are a strict superset of the states that can exhibit Bell nonlocality (Wiseman, Jones, Doherty, for projective measurements; Quintino et al., for general measurements).",
     ["wjd", "quintino"], "A steerable state need not violate a Bell inequality.", "Examples: Werner states and isotropic states.")
edge("AU66", "s-pureent", "s-bellnl", "subset", "theorem",
     "Every pure entangled state of two systems violates a Bell inequality (Gisin); for more than two systems the same holds (Popescu, Rohrlich). State-level form of B2.",
     ["gisin", "pr92"], "Pure entangled states are Bell-nonlocal.", "Pure states. The content of both papers is used from memory; the title of the first states the result.")
edge("AU67", "s-graph", "s-pureent", "subset", "derived",
     "A graph state |G> is pure and is the joint +1 eigenvector of K_a = X_a prod_{b in N(a)} Z_b. Let a have a neighbour b. K_b contains Z_a and no other operator on a, so K_b anticommutes with X_a and Y_a: <X_a> = <K_b X_a K_b> = -<X_a> = 0, and likewise <Y_a> = 0. K_a anticommutes with Z_a, so <Z_a> = 0. The reduced state of a is maximally mixed, and a pure state with a mixed marginal is not a product state.",
     ["hein"], "Graph states of connected graphs are pure entangled states.", "Connected graph with two or more vertices.")
edge("AU68", "s-graph", "s-stab", "subset", "definition",
     "A graph state is the joint +1 eigenvector of the commuting Pauli operators K_a = X_a prod_{b in N(a)} Z_b: a stabilizer state.",
     ["hein"], "Graph states are stabilizer states.", "Qubits.")
edge("AU69", "s-boundmagic", "s-magic", "subset", "definition",
     "A bound magic state lies outside the convex hull of the stabilizer states by definition; its discrete Wigner function is nonnegative. Such states exist and cannot be distilled to non-stabilizer target states by stabilizer operations (Veitch et al.).",
     ["veitch12"], "Bound magic states are magic states.", "Odd dimension.")
edge("AU70", "s-cohst", "s-pcl", "subset", "theorem",
     "The P function of the coherent state |alpha> is the delta function at alpha, a probability density.",
     ["glauber", "sudarshan"], "Coherent states are P-classical.", "Continuous variables.")
edge("AU71", "s-cohst", "s-gauss", "subset", "definition",
     "A coherent state is a displaced vacuum state; its Wigner function is the Gaussian of the vacuum, shifted.",
     [], "Coherent states are Gaussian states.", "Continuous variables.")
edge("AU72", "s-squeezed", "s-gauss", "subset", "definition",
     "Squeezed states are the Gaussian states with a quadrature variance below the vacuum value.",
     [], "Squeezed states are Gaussian states.", "Continuous variables.")
edge("AU73", "s-squeezed", "s-pneg", "subset", "derived",
     "For a state with a nonnegative P function and a quadrature x, Var(x) = 1/2 + Var_P(x_alpha), where x_alpha is the quadrature value of the coherent state |alpha> and the second term is the variance of x_alpha under the probability density P: no quadrature variance lies below the vacuum value 1/2. A squeezed state has one that does.",
     ["glauber"], "Squeezed states are P-nonclassical.", "Continuous variables.")
edge("AU74", "s-fock", "s-wneg", "subset", "theorem",
     "A Fock state with n >= 1 is pure and not Gaussian, hence Wigner-negative by Hudson's theorem (S6). Explicitly W_n = ((-1)^n/pi) exp(-r^2) L_n(2 r^2) with r^2 = x^2 + p^2: negative at the origin for odd n, and wherever the Laguerre polynomial L_n is negative for even n >= 2.",
     ["hudson"], "Fock states with at least one photon are Wigner-negative.", "Continuous variables.", proof=True)

# --- rows of the model x effect table added after the exploration proposed two inclusions that separable quantum theory refutes ---
edge("AU75", "m-sepqt", "e-bell", "forbids", "derived",
     "Every bipartite state of separable quantum theory is separable, and local measurements on a separable state have a local-hidden-variable model: no Bell inequality is violated. Stated inside F3 (observation P3 of v2.6); here as a row of the model.",
     [], "Separable quantum theory shows no Bell violation.", "Local measurements; minimal tensor product for states.", proof=True, extra=["refs of F3 (v2.6)"])
edge("AU76", "m-sepqt", "e-steer", "forbids", "derived",
     "A separable state has a local-hidden-state model for every measurement on the other side (AU63), so separable quantum theory shows no steering. Stated inside F3.",
     [], "Separable quantum theory shows no steering.", "Minimal tensor product for states.", proof=True, extra=["refs of F3 (v2.6)"])
edge("AU77", "m-sepqt", "e-ks", "implies", "derived",
     "The single systems of separable quantum theory are quantum systems with all their sharp measurements; in dimension three or more they carry Kochen-Specker sets (PS43).",
     [], "Separable quantum theory is Kochen-Specker contextual.", "Single system of dimension at least 3.", proof=True, extra=["refs of F3 (v2.6)"])
edge("AU78", "m-sepqt", "e-uncert", "implies", "derived",
     "The single systems of separable quantum theory are quantum systems: two sharp observables without a common eigenvector obey the bound of Maassen and Uffink (AU1).",
     ["mu"], "Separable quantum theory shows preparation uncertainty.", "Single system.", proof=True, extra=["refs of F3 (v2.6)"])
edge("AU79", "m-sepqt", "e-ctx", "implies", "derived",
     "Separable quantum theory keeps the generalized contextuality of single quantum systems (F3).",
     [], "Separable quantum theory is contextual in the generalized sense.", "Single system.", proof=True, extra=["refs of F3 (v2.6)"])
edge("AU80", "m-classical", "e-steer", "forbids", "derived",
     "In a simplex theory a bipartite state is a mixture sum_ij p_ij d_i x d_j of products of pure states. The pure states d_j of the second system are hidden states: the conditional states are sigma_(a|x) = sum_ij p_ij p(a|x, i) d_j. Every assemblage has a local-hidden-state model. The open edge I4 concerns which composites of non-classical systems show steering, not this cell.",
     [], "Classical probability theory shows no steering.", "Both systems classical.", proof=True)
# --- second records for three axioms of this round ---
edge("AU81", "ax-landauer", "t-erase", "forbids", "theorem",
     "In the setting of the bound (a system and a thermal reservoir, initially uncorrelated: L17) resetting the system to a pure state lowers its entropy by S(rho) >= 0 and dissipates at least kT S(rho) of heat. For a system with a degenerate Hamiltonian the work done equals that heat, so erasure costs work. With a memory that holds quantum information about the system the cost is governed by the conditional entropy H(S|M), which can be negative (Q13); the standard formulation of the principle does not extend to that case (del Rio et al.).",
     ["rw", "delrio"], "Without side information, Landauer's bound rules out erasure with a net gain of work.", "System with a degenerate Hamiltonian; system and reservoir initially uncorrelated; no memory with information about the system.")
edge("AU82", "ax-ssr", "s-cohE", "hides", "theorem",
     "Parties without a reference frame for a group can prepare only invariant states and perform only covariant operations (L15). For them a state and its average over the group, for time translations the dephasing between energy eigenspaces, give the same statistics: coherence between the sectors cannot be observed, and it becomes a resource that can be quantified and consumed. For the group of time translations this is the statement N1.",
     ["brs07"], "Without a shared reference frame, coherence between the sectors of the superselection rule is hidden.", "Covariant operations with invariant readout.")
edge("AU83", "e-munc", "e-uncert", "not_implies", "derived",
     "The observables of AU2 do not commute, so they are incompatible and every approximate joint measurement of them has errors (AU4); they share an eigenvector, so no state-independent preparation uncertainty relation holds for them.",
     [], "Measurement uncertainty does not imply a state-independent preparation uncertainty relation.", "Example of AU2, dimension 3.", proof=True)
edge("AU84", "e-ab", "s-ent", "open", "open",
     "Is the Aharonov-Bohm phase generated by entanglement? With a classical potential the phase needs no entanglement. When the source is treated quantum mechanically the effect is explained by the local action of the field of the electron on the source, 'the same core as quantum entanglement' (Vaidman); with a quantised field the phase is mediated locally by entanglement between the charge and the photons (Marletto, Vedral). Whether the effect is evidence against a local account is thereby contested.",
     ["vaidman12", "mv20"], "Open: whether the Aharonov-Bohm phase is locally generated through entanglement with the source or the field.", "Models with a quantised source or field.", note="Open question: the two abstracts state the claims quoted")
edge("AU85", "e-cnonsep", "t-chdisc", "enables", "theorem",
     "Two no-signalling channels that no circuit with a fixed order of use distinguishes perfectly are distinguished perfectly by a superposition of the two orders: the quantum switch, a causally nonseparable process, is the resource.",
     ["chir"], "Causal nonseparability enables the perfect discrimination of certain pairs of no-signalling channels.", "Quantum switch.")
edge("AU86", "t-embezzle", "t-catalysis", "implies", "partial",
     "Embezzlement is catalysis in an approximate sense: the conversion is made possible by an auxiliary entangled state that is returned up to an error which vanishes as its dimension grows, and it needs no communication (van Dam, Hayden). Exact catalysis returns the catalyst unchanged (Jonathan, Plenio).",
     ["vdh", "jp"], "Embezzlement is approximate catalysis.", "Approximate: the catalyst changes by a vanishing amount.")

EDGES = [{k: v for k, v in e.items() if not k.startswith("_")} for e in E]
PLAIN = {e["id"]: {"r": e["_r"], "c": e["_c"]} for e in E}

WITNESSES = {
    "w-eur": {"requires": {"model": [["m-spekkens", "not specific to quantum theory: epistricted theories have uncertainty relations (AU6)"]],
                           "state": [["s-thermal", "none: the bound is state-independent"]],
                           "process": [["p-incompset", "two sharp observables without a common eigenvector (REQ.EUR)"]]},
              "blind": [], "note": "With a quantum memory the same quantities witness entanglement (L11).", "combos": []},
    "w-mandel": {"requires": {"model": [["m-quantum", "field quantisation: no mixture of coherent states gives Q < 0"]],
                              "state": [["s-pneg", "P-nonclassical light (REQ.Mandel)"]],
                              "process": [["p-nongauss", "photon counting, a non-Gaussian measurement"]]},
                 "blind": [], "note": "Not faithful: squeezed vacuum is P-nonclassical and super-Poissonian.", "combos": []},
    "w-causal": {"requires": {"model": [["m-quantum", "process-matrix framework with quantum local operations"]],
                              "state": [["s-coh", "for the quantum switch: a control system coherent in the basis that labels the two orders"]],
                              "process": [["p-switch", "a causally nonseparable process (REQ.CausalW)"]]},
                 "blind": [], "note": "Device-dependent: the local operations are trusted. The device-independent test is a causal inequality, which the quantum switch does not violate (AU33).", "combos": []},
}

INCL_S = [
    {"id": "AU22", "sub": "s-wneg", "sup": "s-pneg", "scope": ["cv"]},
    {"id": "AU23", "sub": "s-pcl", "sup": "s-sep", "scope": ["cv"]},
    {"id": "AU24", "sub": "s-ent", "sup": "s-pneg", "scope": ["cv"]},
    {"id": "AU25", "sub": "s-thermal", "sup": "s-pcl", "scope": ["cv"]},
    {"id": "AU62", "sub": "s-bellnl", "sup": "s-steerable", "scope": []},
    {"id": "AU63", "sub": "s-steerable", "sup": "s-ent", "scope": []},
    {"id": "AU66", "sub": "s-pureent", "sup": "s-bellnl", "scope": []},
    {"id": "AU67", "sub": "s-graph", "sup": "s-pureent", "scope": ["even-d"]},
    {"id": "AU68", "sub": "s-graph", "sup": "s-stab", "scope": ["even-d"]},
    {"id": "AU69", "sub": "s-boundmagic", "sup": "s-magic", "scope": ["odd-d"]},
    {"id": "AU70", "sub": "s-cohst", "sup": "s-pcl", "scope": ["cv"]},
    {"id": "AU71", "sub": "s-cohst", "sup": "s-gauss", "scope": ["cv"]},
    {"id": "AU72", "sub": "s-squeezed", "sup": "s-gauss", "scope": ["cv"]},
    {"id": "AU73", "sub": "s-squeezed", "sup": "s-pneg", "scope": ["cv"]},
    {"id": "AU74", "sub": "s-fock", "sup": "s-wneg", "scope": ["cv"]},
]
# scope that belongs to the definition of a cluster: an inclusion that holds under this scope holds for every member
INTRINSIC = {"s-pcl": ["cv"], "s-pneg": ["cv"], "s-gauss": ["cv"], "s-cohst": ["cv"], "s-squeezed": ["cv"], "s-fock": ["cv"],
             "s-boundmagic": ["odd-d"], "s-graph": ["even-d"]}
INCL_P = [{"id": "AU27", "sub": "p-linopt", "sup": "p-gaussU", "scope": []}]
INCL_W = [{"id": "AU59", "sub": "w-steer", "sup": "w-entw", "scope": []}]
CHAIN_FOLLOW_IDS = ["AU1", "AU8", "AU9", "AU14", "AU32", "AU36", "AU42", "AU43"]
PRESETS = [["s-pneg", "p-linopt"], ["s-fock", "p-linopt"], ["s-pureent", "p-incompset"], ["e-uncert", "e-steer"], ["s-cohE", "p-luders"], ["e-ghz"]]


def extend_net(net, plain):
    ids = {n["id"] for n in net["nodes"]}
    for n in NODES:
        assert n["id"] not in ids, n["id"]
        net["nodes"].append(dict(n, round=ROUND))
    ids |= {n["id"] for n in NODES}
    eids = {e["id"] for e in net["edges"]}
    by_id = {e["id"]: e for e in net["edges"]}
    for e, raw in zip(EDGES, E):
        assert e["id"] not in eids and e["source"] in ids and e["target"] in ids, e["id"]
        e = dict(e)
        for x in raw["_x"]:                                   # "refs of E7 (v2.6)" -> the references of that edge
            src = x.split()[2]
            e["refs"] = [r for r in e["refs"] if r != x] + [r for r in by_id[src]["refs"] if r not in e["refs"]]
        net["edges"].append(e)
    assert not set(PLAIN) & set(plain)
    plain.update(PLAIN)
    for w, rec in WITNESSES.items():
        assert w not in net["witnesses"]
        net["witnesses"][w] = rec


# ----------------------------------------------------------------------------- hyperedges
def add_hyper(hyper, refs_of, crefs):
    C = {}

    def h(id, sig, tail, head, mod, status, reading, guard, scope, frm, keys, extra=(), proof=False, note=""):
        hyper(id, sig, tail, head, mod, status, reading, guard, scope, frm, cite(*keys) + list(extra))
        C[id] = check_of(status, keys, proof, note, id)

    # detection
    h("K41", "detect", ["s-pneg", "p-nongauss"], ["w-mandel"], "fires", "theorem",
      "P-nonclassical light can show sub-Poissonian counting statistics and antibunching: a single-photon state has Q = -1 and g2(0) = 0.",
      "Continuous variables; photon counting. Antibunching was first observed in resonance fluorescence (Kimble, Dagenais, Mandel). Not every P-nonclassical state fires as it stands: squeezed vacuum has Q > 0.",
      ["cv"], ["AU28", "AU29"], ["kdm", "mandel79"], proof=True)
    h("K42", "detect", ["s-coh", "p-switch"], ["w-causal"], "fires", "theorem",
      "The quantum switch with its control system in a coherent superposition of the two orders is causally nonseparable, and a causal witness detects it.",
      "Coherence of the control in the basis that labels the orders; with an incoherent control the process is a mixture of the two orders.",
      [], ["AU34"], ["abc", "cdpv"])
    h("K43", "detect", ["p-incompset"], ["w-eur"], "fires_all", "theorem",
      "For two sharp observables without a common eigenvector every state obeys a nontrivial entropic uncertainty bound: the relation is state-independent, and the state slot of the record is empty.",
      "H(A) + H(B) >= -2 log c with c < 1, for every state.",
      [], ["AU1", "AU3"], ["mu"], proof=True)
    # requirements
    h("REQ.Mandel", "require", ["w-mandel"], ["s-pneg"], "requires", "theorem",
      "Sub-Poissonian statistics and antibunching occur only for P-nonclassical states.",
      "A mixture of coherent states gives a mixture of Poisson distributions.", ["cv"], ["AU29"], ["mandel79", "glauber"])
    h("REQ.CausalW", "require", ["w-causal"], ["p-switch"], "requires", "theorem",
      "A causal witness has a negative expectation only on a causally nonseparable process.",
      "By construction of the witness.", [], ["AU34"], ["abc"])
    h("REQ.EUR", "require", ["w-eur"], ["p-incompset"], "requires", "theorem",
      "A nontrivial entropic uncertainty bound needs two sharp observables that do not commute.",
      "Commuting sharp observables have a common eigenbasis, so c = 1.", [], ["AU1"], ["mu"])
    # complement
    hyper("X7", "order", ["s-pcl"], ["s-pneg"], "excludes", "definition",
          "P-classical and P-nonclassical states are complements among the states of light.", "Continuous variables.", ["cv"], [], cite("glauber", "sudarshan"))
    C["X7"] = check_of("definition", ["glauber", "sudarshan"])
    # transformations
    h("T9", "transform", ["s-pneg", "p-linopt"], ["s-ent"], "can_create", "theorem",
      "A beam splitter turns P-nonclassical light into entangled light: a single photon and vacuum give (|1,0> + |0,1>)/sqrt 2; two single photons give the Hong-Ou-Mandel state (|2,0> - |0,2>)/sqrt 2.",
      "Continuous variables. The entanglement that linear optics can generate from a single-mode state measures its nonclassicality (entanglement potential of Asboth et al.).",
      ["cv"], ["AU24"], ["ksbk", "acr"], proof=True)
    h("T10", "transform", ["s-pcl", "p-linopt"], ["s-ent"], "cannot_create", "theorem",
      "Passive linear optics cannot entangle P-classical light.",
      "Continuous variables. A product of coherent states goes to a product of coherent states; mixtures stay mixtures. Nonclassicality of the input as a prerequisite for entanglement at a beam splitter: Kim et al.",
      ["cv"], ["AU23"], ["ksbk", "glauber"], proof=True)
    h("T11", "transform", ["s-pcl", "p-linopt"], ["s-pneg"], "cannot_create", "derived",
      "Passive linear optics cannot make P-classical light nonclassical.",
      "Continuous variables. Same argument as T10; with AU24 it implies T10.", ["cv"], ["AU23", "AU24"], ["glauber"])
    # tasks
    h("Q5", "task", ["s-ent", "p-locc"], ["t-teleport"], "achieves", "theorem",
      "Shared entanglement with local operations and classical communication teleports an unknown state.",
      "A maximally entangled pair teleports perfectly.", [], [], ["bbcjpw"])
    h("Q6", "task", ["s-sep", "p-locc"], ["t-teleport"], "cannot_achieve", "theorem",
      "Without entanglement no protocol beats the classical teleportation fidelity.",
      "The optimal fidelity is f = (F d + 1)/(d + 1) with F the maximal singlet fraction, and F <= 1/d for separable states.", [], [], ["hhh"])
    h("Q7", "task", ["s-bound", "p-locc"], ["t-teleport"], "cannot_achieve", "theorem",
      "No bound entangled state gives a better teleportation fidelity than the classical channel.",
      "Benchmark: average fidelity.", ["fidelity-bench"], [], ["hhh"])
    h("Q8", "task", ["s-bound", "p-locc"], ["t-teleport"], "achieves", "theorem",
      "Every entangled state, bound entangled ones included, implements a teleportation channel that no classical strategy reproduces, when all the data of the experiment are used.",
      "Benchmark: the full set of teleported states and outcomes, not the average fidelity.", ["fulldata-bench"], [], ["css"])
    h("Q9", "task", ["s-ent", "p-unitary"], ["t-dense"], "achieves", "theorem",
      "A shared maximally entangled pair and a local unitary let one transmitted qubit carry two bits.",
      "Local unitary encoding followed by transmission of the encoded qubit.", [], [], ["bw"])
    h("Q10", "task", ["s-sep", "p-unitary"], ["t-dense"], "cannot_achieve", "theorem",
      "Without shared entanglement one qubit carries at most one bit.",
      "Holevo bound; stated here from memory, the cited paper states the comparison.", [], [], ["bw"])
    h("Q11", "task", ["s-coh", "p-switch"], ["t-chdisc"], "achieves", "theorem",
      "A superposition of the two orders discriminates perfectly between pairs of no-signalling channels that no circuit with a fixed order distinguishes perfectly.",
      "Control system coherent in the basis that labels the orders.", [], ["K42"], ["chir"])
    h("Q12", "task", ["s-pureent", "p-incompset"], ["t-selftest"], "achieves", "theorem",
      "Every pure bipartite entangled state can be self-tested.",
      "Pure states; suitable incompatible local measurements.", [], ["AU39"], ["cgs", "my"])
    h("Q13", "task", ["s-ent", "p-thermalops"], ["t-erase"], "achieves", "theorem",
      "With a memory entangled with the system, the work cost of erasure is proportional to the conditional entropy H(S|M), which is negative: erasure yields work.",
      "The entanglement is consumed.", [], [], ["delrio"])
    h("Q14", "task", ["s-sep", "p-thermalops"], ["t-erase"], "cannot_achieve", "derived",
      "If system and memory are not entangled, erasure yields no work.",
      "The cost is proportional to H(S|M), and the conditional entropy of a separable state is nonnegative.", [], ["Q13"], ["delrio"])
    h("Q15", "task", ["s-ent", "p-locc"], ["t-catalysis"], "achieves", "theorem",
      "An entangled catalyst makes local transformations of pure entangled states possible that are impossible without it, and is returned unchanged.",
      "Pure bipartite states.", [], [], ["jp"])
    h("Q16", "task", ["s-ent", "p-locc"], ["t-embezzle"], "achieves", "theorem",
      "With a suitable family of entangled catalysts any pure bipartite entangled state is converted into any other to unlimited accuracy without communication.",
      "Approximate; the catalyst is changed by an amount that vanishes as its dimension grows.", [], [], ["vdh"])
    h("Q17", "task", ["s-cohE", "p-cov"], ["t-bcast"], "achieves", "theorem",
      "A coherence reservoir can be used repeatedly to enable coherent operations on other systems without losing that ability.",
      "'Catalytic coherence' of Aberg: the reservoir's state changes and correlations build up; a weak form of broadcasting.", ["inf-ref"], ["L16"], ["aberg", "lm"])
    h("Q18", "task", ["s-cohE", "p-cov"], ["t-bcast"], "cannot_achieve", "theorem",
      "Coherence and asymmetry cannot be broadcast; even the weak form realised by catalytic coherence is impossible with a reference of finite dimension.",
      "Covariant operations.", ["fin-ref"], ["T1"], ["lm"])
    # logic
    h("L11", "logic", ["e-uncert", "s-ent"], ["t-witness"], "jointly_enable", "theorem",
      "With a quantum memory the uncertainty bound depends on the entanglement between system and memory, so observed uncertainties below the memoryless bound witness entanglement.",
      "H(A|M) + H(B|M) >= -2 log c + H(S|M); the last term is negative only for entangled states.", [], ["AU3"], ["berta"])
    h("L12", "logic", ["e-uncert", "e-steer"], ["e-pr"], "jointly_exclude", "theorem",
      "The degree of nonlocality of a theory is fixed by the strength of its uncertainty relations and of its steering: uncertainty relations of quantum strength exclude superquantum correlations even with perfect steering.",
      "Fine-grained uncertainty relations; CHSH game.", [], ["E8"], ["ow"])
    h("L13", "logic", ["ax-nosig", "e-bell"], ["e-monog", "e-nobc"], "jointly_imply", "theorem",
      "In any no-signalling theory, nonlocal correlations are monogamous and cannot be cloned perfectly.",
      "Quantum case of the trade-off for CHSH: Toner.", [], ["L1"], ["mag", "toner"])
    h("L14", "logic", ["s-ent", "p-unitary"], ["e-friend"], "jointly_enable", "theorem",
      "Two entangled systems, each measured by a friend whose measurement the superobserver can undo by a unitary, give correlations that violate the local-friendliness inequalities.",
      "Unitary control on the scale of an observer.", [], ["AU35"], ["bong"])
    h("L15", "logic", ["ax-ssr"], ["p-cov", "s-tts"], "jointly_generate", "theorem",
      "Without a shared reference frame for a group, the operations that can be performed are the covariant ones and the states that can be prepared the invariant ones; for time translations these are the covariant operations and the time-translation-symmetric states of the network.",
      "Stated at the level of the abstract and from memory of the cited review.", [], [], ["brs07"])
    h("L16", "logic", ["s-cohE", "p-cov"], ["p-unitary"], "jointly_enable", "theorem",
      "A coherent reference state lets covariant operations simulate operations that are not covariant, to an accuracy that grows with the size of the reference.",
      "Approximate. Repeatable in Aberg's sense only with a reference of infinite dimension (Q17, Q18).", [], ["L15"], ["brs07", "aberg"])
    h("L17", "logic", ["s-thermal", "p-unitary"], ["ax-landauer"], "jointly_imply", "theorem",
      "For a system and a reservoir that start uncorrelated, the reservoir in a Gibbs state, and evolve by a joint unitary, the heat given to the reservoir is at least kT times the entropy decrease of the system.",
      "Equality version: beta Q = Delta S + I(S':R') + D(rho_R' || rho_R), with both extra terms nonnegative.", [], [], ["rw", "landauer"], proof=True)
    h("L18", "logic", ["s-thermal", "p-projE"], ["ax-fluct"], "jointly_imply", "theorem",
      "For a system that starts in a Gibbs state, the work statistics of the two-point measurement scheme obey the Jarzynski equality.",
      "The first energy measurement does not disturb a Gibbs state (K33). For states with energy coherence the scheme is invasive (K32, G4).", [], ["P8", "K33"], ["jarz", "tlh"], proof=True)
    h("L19", "logic", ["s-cohE", "p-luders"], ["e-zeno"], "jointly_imply", "theorem",
      "Frequent sharp measurements of whether the system is still in its initial state freeze the evolution: the survival probability tends to 1 as the interval between the measurements tends to 0.",
      "The initial state is not an energy eigenstate. Two-level example: survival probability cos^(2N)(theta/N).", [], ["AU42"], ["ms", "itano"], proof=True)
    # --- part C: records on the sub-clusters of the state layer
    h("K44", "detect", ["s-boundmagic", "p-clifford"], ["w-wig", "w-kcbs", "w-ncineq"], "blind", "theorem",
      "A bound magic state processed by stabilizer operations and Pauli measurements has a nonnegative Wigner representation of the state, the operations and the measurements: no negativity witness and no noncontextuality inequality built from stabilizer measurements fires.",
      "Odd dimension. The nonnegative representation is a noncontextual model and gives an efficient classical simulation (Veitch et al.); a noncontextuality inequality built from stabilizer measurements is violated exactly by the Wigner-negative states (C1).",
      ["odd-d"], ["C1", "S5", "K9-not", "K10-not"], ["veitch12", "howard"])
    h("K45", "detect", ["s-bellnl", "p-incompset"], ["w-bell"], "fires_all", "definition",
      "Every Bell-nonlocal state violates a Bell inequality with suitable incompatible local measurements.",
      "Definition of the cluster; that the measurements must be incompatible is REQ.CHSH.", [], ["K20", "K11-not"], ["wjd"])
    h("K46", "detect", ["s-steerable", "p-incompset"], ["w-steer"], "fires_all", "definition",
      "Every steerable state violates a steering inequality with a suitable incompatible measurement set on the steering side.",
      "Definition of the cluster.", [], ["K19"], ["wjd"])
    h("K47", "detect", ["s-ent", "p-incompset"], ["w-steer"], "not_always", "counterexample",
      "Not every entangled state is steerable: Werner states and isotropic states in a range of the mixing parameter have a local-hidden-state model.",
      "Projective measurements: Wiseman, Jones, Doherty. General measurements: Quintino et al.", [], ["AU64"], ["wjd", "quintino"])
    h("K48", "detect", ["s-steerable", "p-incompset"], ["w-bell"], "not_always", "counterexample",
      "Not every steerable state violates a Bell inequality.",
      "Projective measurements: Wiseman, Jones, Doherty. General measurements: Quintino et al.", [], ["AU65"], ["wjd", "quintino"])
    h("K49", "detect", ["s-fock", "p-nongauss"], ["w-mandel"], "fires_all", "derived",
      "Every Fock state with n >= 1 photons is sub-Poissonian and antibunched: the photon-number variance is zero, so Q = -1, and g2(0) = 1 - 1/n < 1.",
      "Continuous variables; photon counting.", ["cv"], ["K41"], ["mandel79"], proof=True)
    h("K50", "detect", ["s-squeezed", "p-nongauss"], ["w-mandel"], "fires", "derived",
      "A squeezed state can be sub-Poissonian: the displaced squeezed state with real amplitude alpha and squeezing r of the amplitude quadrature has <n> = alpha^2 + sinh^2 r and Var n = alpha^2 exp(-2r) + 2 sinh^2 r cosh^2 r, so Q < 0 for large alpha (alpha = 3, r = 0.5: Q = -0.57).",
      "Continuous variables; photon counting. Existence statement.", ["cv"], ["K41"], [], proof=True)
    h("K50-not", "detect", ["s-squeezed", "p-nongauss"], ["w-mandel"], "not_always", "derived",
      "Not every squeezed state is sub-Poissonian: squeezed vacuum has <n> = sinh^2 r and Var n = 2 sinh^2 r cosh^2 r, so Q = cosh 2r > 0.",
      "Continuous variables; photon counting.", ["cv"], ["AU26", "AU29"], [], proof=True)
    hyper("X8", "order", ["s-boundmagic"], ["s-wneg"], "forbids", "definition",
          "A bound magic state has a nonnegative Wigner function: the Wigner-negative states and the bound magic states are the two disjoint parts of the magic states in odd dimension.",
          "Odd dimension.", ["odd-d"], ["S5", "AU69"], cite("veitch12"))
    C["X8"] = check_of("definition", ["veitch12"])
    h("T12", "transform", ["s-fock", "p-linopt"], ["s-ent"], "can_create", "theorem",
      "A beam splitter entangles a Fock state with the vacuum: one photon gives (|1,0> + |0,1>)/sqrt 2 up to a phase.",
      "Continuous variables. The example of T9.", ["cv"], ["T9", "AU74"], ["ksbk"], proof=True)
    h("T13", "transform", ["s-squeezed", "p-linopt"], ["s-ent"], "can_create", "derived",
      "A beam splitter entangles squeezed vacuum with the vacuum: the output is a pure two-mode Gaussian state whose single-mode marginals are mixed.",
      "Continuous variables. Squeezed inputs as the Gaussian case of 'nonclassicality as a prerequisite': Kim et al.", ["cv"], ["T9", "AU73"], ["ksbk"], proof=True)
    h("Q19", "task", ["s-boundmagic", "p-clifford"], ["t-mbqc"], "cannot_achieve", "theorem",
      "Bound magic states injected into stabilizer circuits give no universal quantum computation: they cannot be distilled, and the circuits are efficiently simulable.",
      "Odd dimension.", ["odd-d"], ["K44", "Q2"], ["veitch12"])
    h("L21", "logic", ["ax-fluct", "s-cohE"], ["w-workq"], "jointly_imply", "theorem",
      "For states with energy coherence, a description of work that agrees with the two-point measurement scheme on energy-diagonal states, and so obeys the fluctuation theorem there, either is a work quasiprobability or fails to describe protocols that exhibit contextuality.",
      "No measurement scheme has the average energy change as its mean work for all states and agrees with the two-point scheme on states without energy coherence (Perarnau-Llobet et al.).",
      [], ["G4", "L18", "P8"], ["lost18", "pl17"])
    h("L20", "logic", ["s-pureent", "p-incompset"], ["e-logic"], "jointly_enable", "theorem",
      "Almost every pure entangled state of two two-level systems admits Hardy's proof of nonlocality without inequalities; the maximally entangled states are the exception.",
      "Two two-level systems; suitable local measurements. Title and standard content of the cited paper.", [], ["AU10"], ["hardy"])
    return C


# ----------------------------------------------------------------------------- families inside a layer
# "sub is a special case of sup".  cond: a condition in words (the inclusion is then drawn dashed and never assumed);
# dom "quantum": the arc is a statement of quantum theory and is used only for quantum theory and its sub-theories;
# closure False: not used when the model x effect table is closed.
FAMILY = {
    "effect": {
        "rep": ["e-ltp", "e-incomp", "e-ctx", "e-interf2"],
        "arcs": [
            ("PS15", "e-bell", "e-nojoint", {}), ("PS16", "e-ksdep", "e-nojoint", {}), ("PS17", "e-ks", "e-nojoint", {}), ("C14", "e-ks", "e-ksdep", {}),
            ("PS18", "e-nojoint", "e-incomp", {}), ("PS9", "e-incomp", "e-ltp", {}), ("PS32", "e-lg", "e-ltp", {}), ("C10", "e-weak", "e-ctx", {}),
            ("AU1", "e-uncert", "e-incomp", {}), ("AU4", "e-munc", "e-incomp", {}), ("AU4", "e-incomp", "e-munc", {}),
            ("AU8", "e-ghz", "e-logic", {}), ("AU9", "e-logic", "e-bell", {}), ("AU14", "e-pr", "e-bell", {}), ("AU36", "e-friend", "e-bell", {}),
            ("AU32", "e-cineq", "e-cnonsep", {}), ("AU42", "e-zeno", "e-ltp", {}), ("AU43", "e-ab", "e-geom", {}), ("AU44", "e-geom", "e-interf2", {}),
            ("AU31", "e-hom", "e-interf2", {}), ("AU21", "e-pps", "e-weak", {}),
            ("B1", "e-bell", "e-steer", {"cond": "quantum theory", "dom": "quantum"}),
            ("B6", "e-steer", "e-incomp", {"cond": "quantum theory", "dom": "quantum"}),
            ("PS4", "e-ltp", "e-interf2", {"cond": "quantum theory, sharp alternatives, Lüders update", "dom": "quantum"}),
            ("PS4", "e-interf2", "e-ltp", {"cond": "quantum theory, sharp alternatives, Lüders update", "dom": "quantum"}),
            ("PS20", "e-nojoint", "e-ctx", {"cond": "sharp quantum measurements", "dom": "quantum"}),
            ("PS12", "e-kd", "e-ltp", {"cond": "second measurement free", "dom": "quantum-full"}),
            ("PS34", "e-lg", "e-kd", {"cond": "three-projector Kirkwood-Dirac distribution", "closure": False}),
            ("PS36", "e-lg", "e-incomp", {"cond": "sharp measurements with Lüders update", "dom": "quantum"}),
            ("AU19", "e-pps", "e-ctx", {"cond": "Lüders update, probabilities 0 or 1", "dom": "quantum"}),
            ("AU20", "e-pps", "e-ksdep", {"cond": "probabilities 0 or 1, nonorthogonal pre- and post-selection", "dom": "quantum"}),
            ("AU46", "e-kd", "e-geom", {"cond": "pure states, geodesic triangles", "closure": False}),
            ("AU46", "e-geom", "e-kd", {"cond": "pure states, geodesic triangles", "closure": False}),
        ],
        "not_admitted": [
            ("A6", "an equivalence with negativity in every quasiprobability representation, not with the Kirkwood-Dirac distribution of one experiment"),
            ("A9", "relative to all quantum channels: read as an equivalence of effects it contradicts A2 together with AU45 (no-broadcasting holds in every non-classical theory, noncontextual ones included)"),
            ("A11", "status partial: holds when all quantum states are available"),
            ("B6", "the converse half of B6 (every incompatible set can demonstrate steering) needs a suitable entangled state: an equivalence of resources, not an inclusion between effects of one experiment; the half 'steering needs incompatibility' is an arc"),
            ("B7", "status partial; the inclusion Bell <= incompatibility follows from PS15 and PS18"),
            ("B15", "status partial: a map between scenarios, not an inclusion"), ("B16", "status partial: a trade-off"),
            ("C9", "status partial"), ("PS35", "status partial: one setting"), ("G4", "a witness relation"),
        ],
    },
    "state": {"rep": [], "arcs": [("S3", "s-thermal", "s-tts", {}), ("S7", "s-zerodisc", "s-sep", {}), ("S10", "s-bound", "s-ent", {}), ("S2", "s-ent", "s-discord", {}),
                                    ("S4", "s-cohE", "s-coh", {"scope": ["energy-basis"]}), ("S1", "s-ent", "s-coh", {"scope": ["product-basis"]}),
                                    ("S5", "s-wneg", "s-magic", {"scope": ["odd-d"]}), ("AU22", "s-wneg", "s-pneg", {"scope": ["cv"]}),
                                    ("AU23", "s-pcl", "s-sep", {"scope": ["cv"]}), ("AU24", "s-ent", "s-pneg", {"scope": ["cv"]}), ("AU25", "s-thermal", "s-pcl", {"scope": ["cv"]}),
                                    ("AU62", "s-bellnl", "s-steerable", {}), ("AU63", "s-steerable", "s-ent", {}), ("AU66", "s-pureent", "s-bellnl", {}),
                                    ("AU67", "s-graph", "s-pureent", {"scope": ["even-d"]}), ("AU68", "s-graph", "s-stab", {"scope": ["even-d"]}),
                                    ("AU69", "s-boundmagic", "s-magic", {"scope": ["odd-d"]}), ("AU70", "s-cohst", "s-pcl", {"scope": ["cv"]}),
                                    ("AU71", "s-cohst", "s-gauss", {"scope": ["cv"]}), ("AU72", "s-squeezed", "s-gauss", {"scope": ["cv"]}),
                                    ("AU73", "s-squeezed", "s-pneg", {"scope": ["cv"]}), ("AU74", "s-fock", "s-wneg", {"scope": ["cv"]})],
              "not_admitted": [("A4", "a conversion equivalence between resources, not an inclusion of sets"), ("D1", "a conversion by incoherent operations (T6)")]},
    "process": {"rep": [], "arcs": [("P1", "p-thermalops", "p-cov", {}), ("P5", "p-clifford", "p-unitary", {}), ("PS41", "p-projE", "p-luders", {}),
                                      ("PS42", "p-pauli", "p-luders", {}), ("AU27", "p-linopt", "p-gaussU", {})], "not_admitted": []},
    "witness": {"rep": [], "arcs": [("PS22", "w-bell", "w-marg", {}), ("PS23", "w-kcbs", "w-marg", {}), ("PS24", "w-sic", "w-marg", {}), ("PS25", "w-lgi", "w-nsit", {}), ("AU59", "w-steer", "w-entw", {})], "not_admitted": []},
    "axiom": {"rep": [], "arcs": [("PS27", "ax-mr", "ax-sumrule", {}), ("PS2", "ax-sumrule", "ax-sorkin", {}), ("AU49", "ax-consist", "ax-sumrule", {"cond": "within one family of histories"})],
              "not_admitted": [("AU51", "status partial: approximate"), ("GN6", "a derivation of one axiom from another structure, not an inclusion"), ("GN9", "a derivation, not an inclusion")]},
    "model": {"rep": ["m-quantum"], "arcs": [("AU52", "m-gaussian", "m-quantum", {}), ("AU53", "m-stab-odd", "m-quantum", {}), ("AU54", "m-stab-even", "m-quantum", {}),
                                               ("AU55", "m-gaussian", "m-spekkens", {}), ("AU56", "m-stab-odd", "m-spekkens", {})], "not_admitted": []},
    "task": {"rep": [], "arcs": [], "not_admitted": []},
}
# rows of the model x effect table.  "iff": the effect is present exactly in the non-classical theories.
GPT_MODELS = ["m-quantum", "m-realqm", "m-boxworld", "m-spekkens", "m-stab-odd", "m-stab-even", "m-gaussian", "m-sepqt"]
QUANTUM_DOMAIN = ["m-quantum", "m-gaussian", "m-stab-odd", "m-stab-even"]      # arcs proved in quantum theory that keep the experiment: valid in sub-theories
DOMAINS = {"quantum": QUANTUM_DOMAIN, "quantum-full": ["m-quantum"]}             # arcs that need a further state or measurement: full theory only
INCIDENCE = {
    "has": ["C6", "F2", "U3", "E7", "AU6", "AU7", "AU12", "AU13", "AU16", "AU41", "AU58", "AU77", "AU78", "AU79"],
    "lacks": ["C5", "E8", "F1", "PS19", "AU45", "AU57", "AU61", "AU75", "AU76", "AU80"],
    "lacks_rev": ["A5"],                                       # effect -> model edges of kind forbids
    "lacks_cond": {"PS39": "three-time inequalities with Pauli observables"},
    "iff": ["A1", "A2", "PS5"],
    "quantum_has_all_but": ["e-pr", "e-interf3", "e-cineq"],   # every other effect of the network is a quantum effect; whether a causal
                                                               # inequality can be violated by a physically realisable process is not settled
    "not_used": [("D6", "concerns network scenarios; real quantum theory violates Bell inequalities in the standard scenario (AU41)"),
                 ("PS40", "status partial: computed for a single toy bit"), ("I10", "status partial: a witness relation")],
}
RAW_EXTRA = [("A6", "e-ctx", "e-kd"), ("A6", "e-kd", "e-ctx"), ("A9", "e-nobc", "e-ctx"), ("A9", "e-ctx", "e-nobc")]    # read literally, for the raw-mode check


AUDIT_DONE = {
    "uncertainty relations": "e-uncert, e-munc, w-eur", "GHZ and Hardy arguments": "e-ghz, e-logic", "monogamy": "e-monog",
    "teleportation and dense coding": "t-teleport, t-dense", "pre- and post-selection paradoxes": "e-pps",
    "P-function nonclassicality": "s-pcl, s-pneg, p-linopt, w-mandel, e-subpois", "Hong-Ou-Mandel interference": "e-hom",
    "indefinite causal order": "p-switch, w-causal, e-cnonsep, e-cineq, t-chdisc", "Wigner's-friend scenarios": "ax-lf, e-friend",
    "self-testing": "t-selftest", "reference frames and superselection": "ax-ssr", "Landauer's principle and fluctuation theorems": "ax-landauer, ax-fluct, t-erase",
    "the quantum Zeno effect": "e-zeno", "geometric phases and the Aharonov-Bohm effect": "e-geom, e-ab",
    "catalysis and embezzlement": "t-catalysis, t-embezzle, t-bcast", "consistent histories": "ax-consist",
}
SUBCLUSTERS = ["s-steerable", "s-bellnl", "s-pureent", "s-graph", "s-boundmagic", "s-cohst", "s-squeezed", "s-fock"]
STILL_ABSENT = [
    "Hardy-type and GHZ-type witnesses as nodes of the witness layer (the arguments are effects only)",
    "a node for the photon-counting measurement itself (it is placed in the cluster of non-Gaussian operations)",
    "quantum memory as a state cluster (L11 and Q13 name it in the text)",
    "the catalyst as a second state premise (Q15 to Q18 have one state slot)",
    "the classical Pancharatnam phase and the classical Hannay angle (open edge AU48)",
    "further named families of states: Werner and isotropic states, W-class against GHZ-class entanglement, cat states, graph states of qudits, amplitude-squeezed states (the firing part of the mixed tuple Squeezed x non-Gaussian -> Mandel)",
    "sub-clusters for the mixed tuples Discordant x Incompatible sets -> NC-LP (open problem SG6) and Magic x Clifford -> LGI (SG11), which have no standard name",
    "families of processes and of tasks beyond the five recorded inclusions of processes (no inclusion between tasks is recorded)",
    "process tensors and non-Markovianity; quantum Darwinism; the PBR family beyond E11; time crystals and other many-body notions were not searched",
]
# short labels for the model x effect table
SHORT_LABEL = {
    "e-bell": "Bell", "e-steer": "Steering", "e-incomp": "Incompatibility", "e-ks": "KS (state-indep.)", "e-ksdep": "KS (state-dep.)", "e-ctx": "Contextuality",
    "e-nobc": "No-broadcasting", "e-interf2": "Interference", "e-interf3": "3rd-order interf.", "e-weak": "Anom. weak value", "e-kd": "KD nonpositive",
    "e-heat": "Anom. heat flow", "e-pr": "Superquantum", "e-ltp": "LTP violation", "e-nojoint": "No joint distr.", "e-lg": "Leggett-Garg",
    "e-uncert": "Prep. uncertainty", "e-munc": "Meas. uncertainty", "e-logic": "Hardy", "e-ghz": "GHZ", "e-monog": "Monogamy", "e-pps": "PPS paradox",
    "e-subpois": "Sub-Poissonian", "e-hom": "Hong-Ou-Mandel", "e-cnonsep": "Causal nonsep.", "e-cineq": "Causal ineq.", "e-friend": "LF violation",
    "e-zeno": "Zeno", "e-geom": "Geometric phase", "e-ab": "Aharonov-Bohm",
    "m-classical": "Classical", "m-quantum": "Quantum theory", "m-realqm": "Real QM", "m-boxworld": "Boxworld", "m-spekkens": "Epistricted (toy)",
    "m-stab-odd": "Stabilizer, odd d", "m-stab-even": "Stabilizer, qubits", "m-gaussian": "Gaussian QM", "m-sepqt": "Separable QT", "m-aq": "Almost-quantum",
    "m-psiepi": "psi-epistemic",
}
CANDIDATE_NOTE = ("Reading of the candidates. The table is a table of theories: 'has' means that the theory shows the effect in some experiment. A1, A2 and PS5 say that "
                  "incompatibility, no-broadcasting and unavoidable violations of the law of total probability are each present in a theory exactly when the theory is not classical; "
                  "measurement uncertainty is incompatibility (AU4). A candidate 'a is a special case of b' in which b is one of these four and classical probability lacks a therefore holds at the level of theories: "
                  "a theory that shows a is not classical, and every non-classical theory shows b. It is not an inclusion between the two effects in one experiment "
                  "(contextuality does not need incompatible measurements: A10), and no arc records it. The remaining candidates are open.")
OPEN_CANDIDATE_NOTE = ("The three models that bear on the open candidates (quantum theory, the qubit stabilizer subtheory, separable quantum theory) all contain systems on which Kochen-Specker sets exist. "
                       "A theory of a single qubit with sharp measurements only would bear on them and is not a model node.")


def gaps(ctx):
    f, lab = ctx["fam"], ctx["label"]
    resolved, still = [], []
    for r in ctx["refine"]:
        pure = [(x, c) for x, c in r["subs"] if c in ("fires_all", "blind", "hidden")]
        name = "%s x %s -> %s" % (lab(r["s"]), lab(r["p"]), lab(r["w"]))
        if pure:
            resolved.append(name + ": " + ", ".join("%s %s" % (lab(x), {"fires_all": "fires on every state", "blind": "blind", "hidden": "hidden"}[c]) for x, c in pure))
        else:
            still.append(name)
    return [
        ["H6 · added (v3.2)", "Round 6: the sixteen notions of the audit are nodes",
         "Added %d nodes, %d binary edges (AU1-AU%d) and %d hyperedge records. Each notion of card SG12 has at least one node: %s. They had been left out of round 5 on the ground that each needs references of its own. That is a reason to do the work, and no reason to leave the nodes out: a missing node hides every question about it, a node with few edges shows them. Census: %d of %d state x process x witness tuples are charted (%d by records alone). On the %d tuples of version 3.1 no verdict is reversed; %d change from 'fires' to 'mixed' through the new record K47 (not every entangled state is steerable), and %d uncharted tuples become charted." % (
             ctx["nodes"], ctx["edges"], ctx["edges"], ctx["hyper"], "; ".join("%s (%s)" % kv for kv in AUDIT_DONE.items()),
             ctx["charted"], ctx["tuples"], ctx["stored"], ctx["v31_tuples"], ctx["v31_changed"], ctx["v31_newly_charted"])],
        ["H7 · method (v3.2)", "Families inside a layer",
         "A node can be a special case of another node of its own layer: an entangled state is discordant, a GHZ argument is a Bell violation, the CHSH functional is a facet of the marginal problem. The edges that say so (%d, listed in tools/round6.py with the %d same-layer edges that do not, and why) define an order in each layer. The page draws it as nested frames inside the column: the general node on top, its special cases inside. By composition the order gives %d further inclusions that are not stored as edges, and %d exclusions. Checked against every recorded exclusion and counterexample edge of the same layer, the order has %d clashes." % (
             f["arcs"], f["not_admitted"], f["derived"], f["disjoint_derived"], f["clashes"])],
        ["H8 · derived (v3.2)", "What the model x effect table shows",
         "Models are the objects, effects the attributes. %d entries are recorded and %d follow from the two orders (an effect of a sub-theory is an effect of the theory; a model that lacks a general effect lacks its special cases); %d of %d cells remain open. The table refutes %d inclusions between effects, each by a model that has one and lacks the other: steering without Bell violation, signalling in time without contextuality, monogamy and uncertainty without contextuality among them; %d of these re-derive a recorded counterexample edge. Read literally as inclusions, the v2.6 edges A6 and A9 give %d contradictory cells; they are equivalences relative to all quasiprobability representations and to all quantum channels and are not used as inclusions. %d inclusions are neither recorded, derived nor refuted and are supported by at least three models; %d of them hold at the level of theories by A1, A2 and PS5, and %d are open: card SG13." % (
             f["inc_stored"], f["inc_derived"], f["inc_open"], f["inc_cells"], f["refuted_by_model"], f["rederived_seps"], f["raw_conflicts"], f["candidates_effect"],
             f["candidates_effect_theory"], f["candidates_effect"] - f["candidates_effect_theory"])],
        ["H9 · derived (v3.2)", "Sub-clusters found from the detection table",
         "A tuple on which a witness fires for some states of a cluster and provably not for others names two sub-clusters: the states that fire and the rest. %d tuples have records of this kind. The sub-clusters with a standard name are now nodes inside the cluster they refine (%s), and on them the verdict is uniform: %s. Without a named sub-cluster: %s. This closes part of card SG8." % (
             len(ctx["refine"]), ", ".join(lab(x) for x in SUBCLUSTERS), "; ".join(resolved), "; ".join(still) or "none")],
        ["SG13 · open (automation hook)", "Candidate inclusions between effects",
         "Unrefuted, unrecorded, supported by three or more models: %d pairs. Open (%d): %s. Each is a yes/no question; a model that has the first and lacks the second would refute it. %s %s" % (
             f["candidates_effect"], len(f["candidate_list"]), "; ".join("%s ⊂ %s" % (a, b) for a, b in f["candidate_list"]), OPEN_CANDIDATE_NOTE, CANDIDATE_NOTE)],
        ["SG14 · open", "Open cells of the model x effect table",
         "%d cells have no entry. The row of classical probability is filled only where an edge says so: that it shows no interference and no monogamy trade-off is not recorded. Further examples: Leggett-Garg violations in Gaussian quantum mechanics, in the odd-dimensional stabilizer subtheory and in the toy theory beyond one bit (SG10); Kirkwood-Dirac nonpositivity, anomalous weak values and geometric phases in the epistricted theories; the Zeno effect and Hong-Ou-Mandel interference in the toy theory; every effect of round 6 in boxworld and in real quantum theory." % f["inc_open"]],
        ["SG15 · audit", "What is still not a node",
         "After round 6: %s." % "; ".join(STILL_ABSENT)],
    ]


def fix_gaps(gaps_list):
    """The audit card of round 5 is closed by round 6; the card on clusters to refine is partly closed."""
    for g in gaps_list:
        if g[0].startswith("SG12"):
            g[0] = "SG12 · closed in v3.2"
            g[2] = "Version 3.1 listed sixteen notions that were not nodes. Round 6 added them (card H6). The list was: " + "; ".join(AUDIT_DONE) + "."
        if g[0].startswith("SG8"):
            g[0] = "SG8 · partly closed in v3.2 (structure)"
            g[2] = g[2] + " Version 3.2: Bell-nonlocal, steerable and bound magic states are nodes (card H9); the other refinements are open."
    return gaps_list


# ----------------------------------------------------------------------------- the note of the round
PROOFS = [
    ("E1. Entropic uncertainty and common eigenvectors (AU1, AU2, K43, REQ.EUR)",
     "For orthonormal bases {|a_i>}, {|b_j>} Maassen and Uffink give H(A) + H(B) >= -2 log c for every state, c = max |<a_i|b_j>|. The right side is positive iff c < 1, i.e. iff no vector is in both bases up to a phase. "
     "Commuting nondegenerate observables have a common eigenbasis, c = 1. Conversely c = 1 does not need commutation: A = diag(1, 2, 3) and B = 1 on the first level, 1 + sigma_x on the other two, do not commute and share the eigenvector |1>, on which both are sharp."),
    ("E2. All-versus-nothing arguments in the qubit stabilizer subtheory (AU12, AU13)",
     "On (|000> + |111>)/sqrt 2 the operators XYY, YXY, YYX have the value -1 and XXX the value +1. Local values x_k, y_k = +-1 would give (x_1 y_2 y_3)(y_1 x_2 y_3)(y_1 y_2 x_3) = x_1 x_2 x_3, since every y_k occurs twice: the product of the three values -1 would have to equal +1. "
     "Peres-Mermin square: rows (X1, 1X, XX), (1Z, Z1, ZZ), (XZ, ZX, YY); each row and each column consists of commuting operators; the row products are +1, +1, +1 and the column products +1, +1, -1. Values assigned to the nine operators would have the product +1 taken by rows and -1 taken by columns."),
    ("E3. The three-box paradox (AU21) and an edge that was not added",
     "Pre-selection (|A> + |B> + |C>)/sqrt 3, post-selection (|A> + |B> - |C>)/sqrt 3. For the measurement {P_A, 1 - P_A} the rule of Aharonov, Bergmann and Lebowitz gives p(A) = |<post|P_A|pre>|^2 / (|<post|P_A|pre>|^2 + |<post|(1 - P_A)|pre>|^2) = (1/9)/(1/9 + 0) = 1, and likewise p(B) = 1. "
     "Weak values <post|P|pre>/<post|pre>: 1, 1, -1 for A, B, C; they add to 1, so two values 1 force the third to be -1. "
     "The edge 'a logical pre- and post-selection paradox implies a violation of the law of total probability' was considered and is false for the paradox as stated: the probability of the post-selection is 1/9 without an intermediate measurement and 1/9 with either coarse measurement {P_A, 1 - P_A} or {P_B, 1 - P_B}. Only the fine measurement {P_A, P_B, P_C} changes it (to 1/3)."),
    ("E4. P-classical light (AU23, AU24, AU29, AU73, T10, T11)",
     "A state of several modes with P >= 0 is rho = integral of P(alpha_1, ..., alpha_n) |alpha_1><alpha_1| x ... x |alpha_n><alpha_n|: a mixture of product states, hence separable for every partition of the modes (AU23); the contrapositive is AU24. "
     "A passive linear network acts on the mode operators by a unitary matrix U and maps the product coherent state with amplitudes alpha to the product coherent state with amplitudes U alpha; a mixture is mapped to a mixture with the transformed P: the output is P-classical and separable (T10, T11). "
     "Counting: a coherent state has a Poisson photon-number distribution, a mixture has Var n = <n> + Var_P(|alpha|^2) >= <n>, so Q >= 0, and g2(0) = <|alpha|^4>_P / <|alpha|^2>_P^2 >= 1 (AU29). "
     "Quadratures: Var(x) = 1/2 + Var_P(x_alpha) >= 1/2 (AU73); squeezed vacuum has the variance exp(-2r)/2 and is Gaussian, with Q = cosh 2r > 0 (AU26, K50-not)."),
    ("E5. Hong-Ou-Mandel interference (AU30, AU31)",
     "Balanced beam splitter, one photon in each input. The amplitude for one photon in each output is t^2 + r^2 with |t|^2 = |r|^2 = 1/2 and r^2 = -t^2 by unitarity: it vanishes, and the output is (|2,0> - |0,2>)/sqrt 2 up to phases. "
     "Classical fields with intensities I_a, I_b and a uniformly random relative phase phi give output intensities (I_a + I_b)/2 +- sqrt(I_a I_b) cos phi, coincidence rate proportional to ((I_a + I_b)/2)^2 - I_a I_b/2, against ((I_a + I_b)/2)^2 for distinguishable inputs: the dip is 2 I_a I_b/(I_a + I_b)^2 <= 1/2, with equality for equal intensities."),
    ("E6. The Zeno effect is signalling in time (AU42, L19)",
     "Two-level system rotating by the angle theta between orthogonal states, N sharp measurements at equal intervals: the survival probability is cos^(2N)(theta/N), which tends to 1. Without the measurements it is cos^2(theta). "
     "The outcomes are not used: the difference between the two final distributions is the defect of the no-signalling-in-time condition for the sequence."),
    ("E7. Geometric phase, Bargmann invariant and Kirkwood-Dirac entry (AU46, AU47)",
     "For a pure state psi and rank-one projectors, Q(a, b) = Tr(|b><b| |a><a| |psi><psi|) = <b|a><a|psi><psi|b>, the three-vertex Bargmann invariant of (psi, a, b). Its argument is minus the Pancharatnam phase of the geodesic triangle; for a qubit that is half the solid angle of the triangle on the Bloch sphere. "
     "With real amplitudes each factor is real, so the invariant is real and the phase is 0 or pi."),
    ("E8. A consistent family violates no Leggett-Garg inequality (AU50)",
     "Class operators C_alpha = P_3 P_2 P_1 for the histories alpha of a family; sum_alpha C_alpha = 1. Then Tr(C_alpha rho) = sum_beta Tr(C_alpha rho C_beta^dagger). Consistency, Re Tr(C_alpha rho C_beta^dagger) = 0 for alpha different from beta, gives Re Tr(C_alpha rho) = Tr(C_alpha rho C_alpha^dagger) >= 0. "
     "The left side is the real part of the three-time Kirkwood-Dirac distribution, which is then a probability distribution with the sequential pair correlators as marginals (D6 of round 5), and every three-time Leggett-Garg inequality holds."),
    ("E9. Landauer, Jarzynski, erasure with side information (L17, L18, Q14)",
     "L17 (Reeb, Wolf): system S and reservoir R start in rho_S x gamma_R, gamma_R Gibbs at inverse temperature beta, and evolve by a joint unitary. With Delta S the entropy decrease of S and Q the energy increase of R, beta Q = Delta S + I(S':R') + D(rho_R' || gamma_R); the last two terms are nonnegative. "
     "L18: with p_i = exp(-beta e_i)/Z_0 and transition probabilities |<f_j|U|e_i>|^2, sum_ij p_i |<f_j|U|e_i>|^2 exp(-beta(f_j - e_i)) = (1/Z_0) sum_j exp(-beta f_j) = Z_1/Z_0, because sum_i |<f_j|U|e_i>|^2 = 1. The first measurement does not disturb the Gibbs state. "
     "Q14: for a separable state H(S|M) >= 0 (the conditional entropy of a mixture of product states is nonnegative), and the work cost of erasure is proportional to H(S|M) (del Rio et al.): no work is gained."),
    ("E10. Sub-clusters of the state layer (AU62, AU63, AU67, AU74, K49, K50, K50-not, T13)",
     "AU62, AU63: a local-hidden-state model p(a, b|x, y) = sum_k p_k p(a|x, k) Tr(E_b|y sigma_k) is a local-hidden-variable model, and a separable state has one with the sigma_k of its decomposition; so Bell-nonlocal states are steerable and steerable states are entangled. "
     "AU67: for a connected graph every vertex a has a neighbour b; the stabilizer K_b anticommutes with X_a and Y_a and K_a with Z_a, so the three expectations vanish and the reduced state of a is maximally mixed. "
     "AU74, K49: W_n = ((-1)^n/pi) exp(-r^2) L_n(2 r^2), and L_n has n positive zeros, so W_n takes negative values for n >= 1; a Fock state has Var n = 0, Q = -1 and g2(0) = (n - 1)/n. "
     "K50, K50-not: for D(alpha)S(r)|0> with real alpha, <n> = alpha^2 + sinh^2 r and Var n = alpha^2 exp(-2r) + 2 sinh^2 r cosh^2 r; Q < 0 for alpha^2 (1 - exp(-2r)) > 2 sinh^2 r cosh^2 r - sinh^2 r, and Q = cosh 2r > 0 for alpha = 0. "
     "T13: squeezed vacuum and vacuum on a balanced beam splitter give a pure two-mode state with mixed single-mode marginals."),
    ("E11. Two counterexamples found by the exploration (AU60, AU41)",
     "AU60: the exploration listed 'Gibbs states are a special case of stabilizer states' as unrefuted by the witness records. It is false: for H = -(X + Y + Z) the Gibbs state has the Bloch vector tanh(sqrt 3 beta)(1, 1, 1)/sqrt 3 with |r_x| + |r_y| + |r_z| = sqrt 3 tanh(sqrt 3 beta), larger than 1 for beta > 0.38. "
     "AU41: the CHSH value 2 sqrt 2 is reached by the real state (|00> + |11>)/sqrt 2 with the real observables Z, X and (Z +- X)/sqrt 2, so real quantum theory has Bell violations; the v2.6 edge D6 concerns networks."),
]
METHOD = [
    ("Definition", "For two nodes a, b of one layer, a ≤ b ('a is a special case of b') means: for state and process clusters, every member of a is a member of b; for effects, every experiment that shows a shows b; for witnesses, b fires on every state and arrangement on which a fires (Proposition 7 of round 5); for axioms, every theory that satisfies a satisfies b; for models, a is a sub-theory of b or a member of the family b. "
     "A recorded edge is admitted as an arc only if its statement says this; the admitted arcs and the same-layer edges that are not admitted, with the reason, are in `tools/round6.py` (FAMILY) and on the Families tab. An arc can carry a scope token or a condition in words; a condition in words is never assumed."),
    ("Proposition 8 (composition)", "If a ≤ b under the conditions C and b ≤ c under C', then a ≤ c under C and C' together; if C and C' contain incompatible scope tokens nothing follows. *Proof.* An instance of a that satisfies C is an instance of b; if it satisfies C' as well it is an instance of c. ∎ "
     "The scope of an arc is kept even when it belongs to the definition of the smaller node: Fock states are Wigner-negative under 'cv', Wigner-negative states are magic states under 'odd-d', and no inclusion of Fock states in magic states follows."),
    ("Proposition 9 (exclusion)", "If a ≤ a', b ≤ b', and a' and b' have no common instance, then a and b have none, under the union of the conditions. *Proof.* A common instance of a and b would be one of a' and b'. ∎"),
    ("Proposition 10 (table)", "Let has(m, a) mean that some experiment of the model m shows the effect a, and lacks(m, a) that none does. (i) has(m, a) and a ≤ b give has(m, b); (ii) lacks(m, b) and a ≤ b give lacks(m, a); (iii) has(m, a) and m ⊑ M give has(M, a); (iv) lacks(M, a) and m ⊑ M give lacks(m, a). "
     "*Proof.* (i) The experiment that shows a shows b. (ii) Contrapositive of (i). (iii), (iv) An experiment of m is an experiment of M. ∎ "
     "Proviso for (i) and (ii): the arc must be proved for the experiments of m. Arcs proved in quantum theory are applied to quantum theory and its sub-theories when the conclusion concerns the same experiment (B1, PS4, PS20, PS36, AU19, AU20), and to the full theory only when the conclusion needs a further state or measurement (B6 from incompatibility to steering; PS12). Cells obtained through a conditional arc are marked and are not used as evidence."),
    ("Proposition 11 (refutation)", "If has(m, a) and lacks(m, b) hold without condition for one model m, then a ≤ b is false. For clusters and witnesses the same holds with a column of the detection table in place of the model: a stored 'fires' for a and a stored 'blind' or 'hidden' for b on the same column, under compatible scopes. "
     "*Proof.* For effects by Proposition 10 (i). For state clusters: if a ⊆ b, a state of a that fires is a state of b that fires. For process clusters and witnesses likewise, by the transfer rules. ∎ "
     "Columns that hold for every state (records with an empty state slot) carry no information about a state cluster and are not counted."),
    ("One condition per derivation", "A condition in words names a setup (sharp measurements with Lüders update; pure states and geodesic triangles). Two such conditions need not hold in one setup, and their conjunction is not checked by the build. No derived inclusion and no derived entry of the table uses more than one of them."),
    ("Candidates", "An ordered pair (a, b) is a candidate when a ≤ b is not recorded, not derived and not refuted, and every one of at least three objects that has a has b. A candidate is a question. With few objects many candidates are artefacts; each one found in this round was examined and is commented on in section 9."),
    ("Proposition 12 (refinement)", "If a tuple (S, P, w) carries both 'fires' and 'does not always fire', the set F of states of S that fire w under some arrangement of P and its complement in S are both nonempty; on F the verdict is 'fires on every state' and on the complement 'blind'. *Proof.* By the definitions of the two verdicts. ∎ "
     "The build lists such tuples and the verdict of every sub-cluster of S that is a node."),
    ("Drawing", "Each node is drawn inside one generalisation: the unconditional one with the fewest special cases; failing that a conditional one (dashed frame, mark 'if'), provided every node already inside is, under compatible conditions, a special case of it too. The other generalisations are listed with the node. 'Unconditional' is judged relative to the intrinsic scope of the smaller node (INTRINSIC in `tools/round6.py`): coherent states of light are P-classical for every member, although the arc carries the token 'cv'."),
]


def md_note(data):
    N = {n["id"]: n for n in data["nodes"]}
    lab = lambda i: N[i]["label"] if i in N else i
    shl = lambda i: SHORT_LABEL.get(i) or N[i].get("s") or N[i]["label"]
    cs = lambda t: str(t).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace("|", "\\|")
    sym = {"implies": "⇒", "equiv": "⇔", "necessary": "necessary for", "not_implies": "⇏", "forbids": "⊣", "excludes": "⇔¬", "pairs": "detects",
           "subset": "⊂", "generates": "generates", "enables": "enables", "open": "?→", "hides": "hides", "witness": "witnessed via", "hosts": "hosts"}
    new_e = [e for e in data["edges"] if e.get("round") == ROUND]
    new_h = [h for h in data["hyper"] if h.get("round") == ROUND]
    c, F, INC, FS = data["closure"], data["families"], data["incidence"], data["family_stats"]
    tok = data["meta"]["hypergraph"]["scope_tokens"]
    def condw(layer, cond):
        out = []
        for t in cond:
            if t.startswith("cond:"):
                a = next(a for a in F[layer]["arcs"] if a["id"] == t[5:] and a["note"])
                out.append(a["note"])
            else:
                out.append(tok.get(t, t))
        return "; ".join(out)
    L = []
    L.append("# Nonclassicality Network III.2, round 6: the audit notions, sub-clusters of states, families inside a layer (v3.2, %s)\n" % DATE)
    L.append("Generated by `tools/build_v32.py` from `tools/round6.py` and `tools/families.py`; do not edit by hand. The statements, proofs and readings of this round were produced by an AI assistant and have not been reviewed by the author of the network. "
             "Versions 3.0 and 3.1 are unchanged: their nodes, edges, hyperedges and verdicts are present in version 3.2 as they were (checked by `tools/test_hyperclosure.py`).\n")
    L.append("## 1. What this round does\n")
    L.append("**(A) The sixteen notions of the audit are nodes.** Version 3.1 listed them on card SG12 and did not add them. They are added here:\n")
    L.append("| Notion | Nodes |")
    L.append("|---|---|")
    for k, v in AUDIT_DONE.items():
        L.append("| %s | %s |" % (k, ", ".join("`%s` %s" % (i, cs(lab(i))) for i in v.split(", "))))
    L.append("")
    L.append("**(B) Families inside a layer.** A node can be a special case of another node of the same layer. The recorded edges that say so define an order in each layer; the page draws it as nested frames inside the column, and section 6 lists it. "
             "Whether such a clustering can be found, and how far, is answered in four steps: what is recorded (%d arcs), what follows by composition (%d inclusions, %d exclusions), what the evidence refutes (%d inclusions between effects by a model; sections 8 and 9), and what remains as a candidate (%d between effects, %d of them open).\n" % (
                 FS["arcs"], FS["derived"], FS["disjoint_derived"], FS["refuted_by_model"], FS["candidates_effect"], FS["candidates_effect"] - FS["candidates_effect_theory"]))
    L.append("**(C) Sub-clusters of the state layer.** A tuple of the detection table that fires for some states of a cluster and provably not for others names two sub-clusters. The ones with a standard name are added as nodes inside the cluster they refine: %s (section 10).\n" % ", ".join("`%s` %s" % (i, cs(lab(i))) for i in SUBCLUSTERS))
    L.append("## 2. Nodes added (%d)\n" % len(NODES))
    L.append("| ID | Layer | Label | Definition |")
    L.append("|---|---|---|---|")
    for n in NODES:
        L.append("| `%s` | %s | %s | %s |" % (n["id"], n["type"], cs(n["label"]), cs(n["def"])))
    L.append("")
    L.append("## 3. Binary edges added (%d)\n" % len(new_e))
    L.append("| ID | Edge | Kind · status | Reading. Conditions | Technical statement | References | Verification |")
    L.append("|---|---|---|---|---|---|---|")
    for e in new_e:
        pl = data["plain"][e["id"]]
        L.append("| %s | %s %s %s | %s · %s | %s *Conditions:* %s | %s | %s | %s |" % (
            e["id"], cs(lab(e["source"])), sym.get(e["kind"], e["kind"]), cs(lab(e["target"])), e["kind"], e["status"], cs(pl["r"]), cs(pl["c"]), cs(e["statement"]), cs("; ".join(e["refs"])), cs(e["check"])))
    L.append("")
    L.append("## 4. Hyperedge records added (%d)\n" % len(new_h))
    L.append("| ID | Premises | Relation | Conclusions | Status | Reading. Conditions | Scope | References | Verification |")
    L.append("|---|---|---|---|---|---|---|---|---|")
    for h in new_h:
        L.append("| %s | %s | %s | %s | %s | %s *Conditions:* %s | %s | %s | %s |" % (
            h["id"], " + ".join(cs(lab(t)) for t in h["tail"]), cs(data["meta"]["hypergraph"]["modalities"][h["mod"]]), "; ".join(cs(lab(t)) for t in h["head"]), h["status"],
            cs(h["reading"]), cs(h["guard"]), ", ".join(h["scope"]), cs("; ".join(h["refs"])), cs(h["check"])))
    L.append("")
    L.append("## 5. Families: definitions and what is proved\n")
    for title, body in METHOD:
        L.append("**%s.** %s\n" % (title, body))
    L.append("## 6. The families, layer by layer\n")
    L.append("Indentation is 'special case of'. In brackets: the edge or chain of edges that gives the inclusion, and its condition if it has one. ≡ marks equivalent nodes. 'also' lists further generalisations of the node.\n")
    names = {"axiom": "Axioms", "model": "Models", "state": "State clusters", "process": "Process clusters", "witness": "Witnesses", "effect": "Effects", "task": "Tasks"}
    for layer in ("effect", "state", "process", "witness", "model", "axiom", "task"):
        fl = F[layer]
        fams = [f for f in fl["frames"] if f["level"] == 0]
        L.append("### %s (%d nodes, %d families, %d arcs)\n" % (names[layer], len(fl["order"]), len(fams), len(fl["arcs"])))
        if not fl["arcs"]:
            L.append("No edge between two nodes of this layer states an inclusion.\n")
            continue
        inside = {m for f in fl["frames"] for m in f["members"]}
        for i in fl["order"]:
            fi = fl["node"][i]
            if i not in inside:
                continue
            eq = [x for x in fi["equiv"] if fl["order"].index(x) < fl["order"].index(i)]
            line = "  " * fi["depth"] + "- " + ("≡ " if eq else "") + cs(lab(i))
            if fi["parent"] and not eq:
                line += " [%s%s]" % (" + ".join(fi["via"]), (", if: " + cs(condw(layer, fi["cond"]))) if fi["cond"] else "")
            if fi["also"]:
                line += "; also ⊂ " + "; ".join("%s [%s%s]" % (cs(lab(a["sup"])), " + ".join(a["via"]), (", if: " + cs(condw(layer, a["cond"]))) if a["cond"] else "") for a in fi["also"])
            L.append(line)
        single = [cs(lab(i)) for i in fl["order"] if i not in inside]
        L.append("")
        if single:
            L.append("Not in a family (%d): %s.\n" % (len(single), "; ".join(single)))
        if fl["not_admitted"]:
            L.append("Same-layer edges not read as inclusions: " + "; ".join("%s (%s)" % (i, cs(w)) for i, w in fl["not_admitted"]) + ".\n")
    L.append("## 7. Inclusions and exclusions that follow by composition\n")
    for layer in ("effect", "state", "process", "witness", "model", "axiom"):
        fl = F[layer]
        if not fl["derived"]:
            continue
        L.append("### %s: %d derived inclusions\n" % (names[layer], len(fl["derived"])))
        L.append("| Special case | of | Chain | Condition |")
        L.append("|---|---|---|---|")
        for d in fl["derived"]:
            L.append("| %s | %s | %s | %s |" % (cs(lab(d["sub"])), cs(lab(d["sup"])), " + ".join(d["via"]), cs(condw(layer, d["cond"]))))
        L.append("")
    for layer in ("state", "process", "effect"):
        dj = [d for d in F[layer]["disjoint"] if not d["recorded"]]
        if dj:
            L.append("### %s: %d derived exclusions\n" % (names[layer], len(dj)))
            L.append("; ".join("%s ⊥ %s [%s%s]" % (cs(lab(d["a"])), cs(lab(d["b"])), " + ".join(d["by"]), (", if: " + cs(condw(layer, d["cond"]))) if d["cond"] else "") for d in dj) + ".\n")
    L.append("## 8. The model x effect table\n")
    L.append("Rows: effects in family order. Columns: models. `+` has, `-` lacks; in brackets when the entry follows from the two orders and is not recorded; `?` when it depends on a condition. Empty: open. %d recorded, %d derived, %d of %d open.\n" % (
        FS["inc_stored"], FS["inc_derived"], FS["inc_open"], FS["inc_cells"]))
    ms, es = F["model"]["order"], F["effect"]["order"]
    L.append("| Effect | " + " | ".join(cs(shl(m)) for m in ms) + " |")
    L.append("|---|" + "---|" * len(ms))
    for a in es:
        row = []
        for m in ms:
            cell = INC["cells"].get(m + "|" + a)
            if not cell:
                row.append("")
                continue
            g = ("+" if cell[0] == "has" else "-") + ("?" if cell[3] else "")
            row.append(g if cell[1] else "(" + g + ")")
        L.append("| %s%s | " % ("· " * F["effect"]["node"][a]["depth"], cs(shl(a))) + " | ".join(row) + " |")
    L.append("")
    L.append("Recorded entries and their source: " + "; ".join("%s %s %s (%s)" % (cs(shl(k.split("|")[0])), "has" if v[0] == "has" else "lacks", cs(shl(k.split("|")[1])), v[2][0]) for k, v in INC["cells"].items() if v[1] and v[2][0] != "def") + ". "
             "Quantum theory is given every effect of the network except superquantum correlations, third-order interference and causal-inequality violations (whether a causal inequality can be violated by a physically realisable process is not settled).\n")
    L.append("Not used as rows: " + "; ".join("%s (%s)" % (i, cs(w)) for i, w in INC["not_used"]) + ".\n")
    L.append("Raw-mode check: reading the v2.6 edges A6 and A9 literally as inclusions between effects gives %d contradictory cells (%s).\n" % (
        len(INC["raw_conflicts"]), "; ".join("%s / %s: %s against %s" % (cs(shl(o)), cs(shl(a)), "+".join(hb), "+".join(lb)) for o, a, hb, lb in INC["raw_conflicts"][:12])))
    L.append("## 9. Exploration: refuted inclusions and candidates\n")
    L.append("| Layer | Evidence | Recorded | Derived | Refuted | Candidates | Undetermined |")
    L.append("|---|---|---|---|---|---|---|")
    ev = {"effect": "model x effect table", "state": "stored verdicts per (process, witness)", "process": "stored verdicts per (state, witness)", "witness": "stored verdicts per (state, process)"}
    for layer in ("effect", "state", "process", "witness"):
        x = F[layer]["explore"]
        L.append("| %s | %s | %d | %d | %d | %d | %d |" % (names[layer], ev[layer], x["recorded"], x["derived"], len(x["refuted"]), len(x["candidates"]), x["undetermined"]))
    L.append("")
    hw = {"object": "by a %s", "edge": "by a recorded counterexample edge", "exclusion": "by an exclusion"}
    L.append("How the refuted ones were refuted: " + "; ".join(
        names[layer].lower() + " " + ", ".join("%d %s" % (sum(1 for r in F[layer]["explore"]["refuted"] if r["how"] == k), hw[k] % ("model" if layer == "effect" else "probe") if k == "object" else hw[k])
                                               for k in ("object", "edge", "exclusion") if any(r["how"] == k for r in F[layer]["explore"]["refuted"]))
        for layer in ("effect", "state", "process", "witness")) + ".\n")
    xe = F["effect"]["explore"]
    by_m = {}
    for r in xe["refuted"]:
        if r["how"] == "object":
            by_m.setdefault(r["by"], []).append(r)
    L.append("Inclusions between effects refuted by a model: " + "; ".join("%s refutes %d" % (cs(shl(m)), len(v)) for m, v in sorted(by_m.items(), key=lambda kv: -len(kv[1]))) + ". Examples: " +
             "; ".join("%s ⊄ %s (%s)" % (cs(shl(r["sub"])), cs(shl(r["sup"])), cs(shl(r["by"]))) for r in xe["refuted"] if r["how"] == "object" and r["sup"] in ("e-ctx", "e-bell") and r["sub"] in ("e-steer", "e-ltp", "e-uncert", "e-monog", "e-incomp", "e-nobc")) + ".\n")
    op = [k for k in xe["candidates"] if not k["theory"]]
    th = [k for k in xe["candidates"] if k["theory"]]
    L.append("Candidates between effects: %d pairs are unrecorded, underived, unrefuted and supported by at least three models.\n" % len(xe["candidates"]))
    L.append("- Open (%d): " % len(op) + "; ".join("%s ⊂ %s (%d models)" % (cs(shl(k["sub"])), cs(shl(k["sup"])), k["support"]) for k in op) + ". " + OPEN_CANDIDATE_NOTE)
    L.append("- Holding at the level of theories (%d): " % len(th) + "; ".join("%s ⊂ %s" % (cs(shl(k["sub"])), cs(shl(k["sup"]))) for k in th) + ".")
    L.append("")
    L.append(CANDIDATE_NOTE + "\n")
    for layer in ("state", "process", "witness"):
        x = F[layer]["explore"]
        if x["candidates"]:
            L.append("Candidates between %s: " % names[layer].lower() + "; ".join("%s ⊂ %s (%d columns)" % (cs(lab(k["sub"])), cs(lab(k["sup"])), k["support"]) for k in x["candidates"]) + ".\n")
        else:
            L.append("%s: no candidate survives.\n" % names[layer])
    L.append("Nine records of this round came out of the exploration. It proposed that the steering test is a special case of the entanglement witness (true: AU59, now an arc of the witness order) "
             "and that Gibbs states are a special case of stabilizer states (false: AU60 records the counterexample). It showed that the table had no row for joint distributions in the epistricted theories (AU61). "
             "It proposed 'no joint distribution ⊂ Bell violation' and 'preparation uncertainty ⊂ steering'; both are false in separable quantum theory, whose rows were missing from the table although the statement of the v2.6 edge F3 contains them (AU75 to AU79). "
             "The cell classical probability x steering was open and is closed by AU80.\n")
    L.append("## 10. Sub-clusters named by the detection table\n")
    L.append("| Cluster | Probe | Records | Class | Sub-clusters that are nodes, with their verdict |")
    L.append("|---|---|---|---|---|")
    vw = {"fires_all": "fires on every state", "fires": "fires for some state", "blind": "blind", "hidden": "hidden", "mixed": "mixed", "not_always": "does not always fire", "uncharted": "uncharted", "split": "split"}
    for r in data["refine"]:
        L.append("| %s | %s → %s%s | %s | %s | %s |" % (cs(lab(r["s"])), cs(lab(r["p"])), cs(lab(r["w"])), (" [" + ", ".join(r["scope"]) + "]") if r["scope"] else "", ", ".join(r["by"]), vw[r["cls"]],
                                                    "; ".join("%s: %s" % (cs(lab(x)), vw[k]) for x, k in r["subs"]) or "none"))
    L.append("")
    L.append("## 11. Proofs of the derived statements\n")
    for title, body in PROOFS:
        L.append("**%s.** %s\n" % (title, cs(body)))
    L.append("Numerical evaluation: `python3 tools/check_round6.py`.\n")
    L.append("## 12. Census\n")
    L.append("- Nodes %d, binary edges %d, hyperedge records %d." % (len(data["nodes"]), len(data["edges"]), len(data["hyper"])))
    nS, nP, nW = (sum(1 for n in data["nodes"] if n["type"] == t) for t in ("state", "process", "witness"))
    L.append("- State x process x witness tuples: %d (%d x %d x %d). Charted by the records alone: %d. Charted after transfer: %d (blind %d, hidden %d, fires on every state %d, fires %d, mixed %d, split %d, does not always fire %d). Uncharted: %d. Conflicts: %d." % (
        c["tuples"], nS, nP, nW, c["stored"]["charted"], c["full"]["charted"], c["full"].get("blind", 0), c["full"].get("hidden", 0), c["full"].get("fires_all", 0), c["full"].get("fires", 0),
        c["full"].get("mixed", 0), c["full"].get("split", 0), c["full"].get("not_always", 0), c["full"]["uncharted"], c["full"].get("conflict", 0)))
    ch = c["v31_compare"]["changed"]
    assert all(a == "fires" and b == "mixed" and w == "w-steer" for w, k, a, b in ch), ch          # the sentence below is written for this case
    L.append("- On the %d tuples of version 3.1 no verdict is reversed. %d classes change from 'fires' to 'mixed' (%s): the new record K47 says that not every entangled state is steerable (Wiseman, Jones, Doherty), next to K19, which says that some are. %d uncharted tuples became charted." % (
        c["v31_compare"]["tuples"], len(ch), "; ".join("%s x %s -> %s" % (cs(lab(k.split("|")[0])), cs(lab(k.split("|")[1])), cs(lab(w))) for w, k, a, b in ch), c["v31_compare"]["newly_charted"]))
    L.append("- On the %d tuples of version 3.0 the same %d classes change and none is reversed." % (c["v30_compare"]["tuples"], len(c["v30_compare"]["changed"])))
    L.append("- Task tuples with opposite verdicts under incompatible hypotheses: " + "; ".join("%s + %s → %s (%s)" % (cs(lab(t["a"])), cs(lab(t["b"])), cs(lab(t["c"])), ", ".join(t["by"])) for t in c["task_splits"]) + ".")
    L.append("- Families: %d arcs, %d frames, %d derived inclusions, %d derived exclusions, %d clashes." % (FS["arcs"], FS["frames"], FS["derived"], FS["disjoint_derived"], FS["clashes"]))
    L.append("")
    L.append("## 13. References of this round and how each was checked\n")
    L.append("| Reference | Check |")
    L.append("|---|---|")
    for k, (full, lvl) in REFS.items():
        L.append("| %s | %s |" % (cs(full), LEVEL_WORD[lvl]))
    L.append("")
    nlev = {lvl: sum(1 for v in REFS.values() if v[1] == lvl) for lvl in ("text", "abstract", "bib")}
    L.append("%d references: %d with the abstract read on %s, %d with bibliographic data checked against Crossref or the arXiv listing and the content used from memory; none was read in full.\n" % (len(REFS), nlev["abstract"], DATE, nlev["bib"]))
    L.append("## 14. Limits\n")
    L.append("- No paper was read beyond its abstract in this round. The statements that rest on the body of a paper, used from memory, are: AU36 (the local-friendliness assumptions are weaker than Bell's), AU43 (Berry's treatment of the Aharonov-Bohm phase), AU56 (the odd-dimensional stabilizer subtheory as an epistricted theory), AU66 (Gisin; Popescu, Rohrlich), L15 (Bartlett, Rudolph, Spekkens 2007), Q10 (the Holevo bound), AU30 (the classical bound 1/2, which is also derived in E5), AU10 and L20 (Hardy), AU21 (Aharonov, Vaidman).")
    L.append("- AU15 cites the monogamy inequality for three qubits; the general statement for n qubits is not cited. AU16 to AU18 rest on the list of phenomena in the abstract of Spekkens (2007).")
    L.append("- AU55 reads the node 'Spekkens toy / epistricted theories' as the family of epistricted theories, although its v2.6 definition names the discrete case.")
    L.append("- The model x effect table has %d models and is thin: %d of %d cells are open, and several candidates of section 9 are artefacts of that. The row of quantum theory is filled by the convention stated in section 8." % (len(ms), FS["inc_open"], FS["inc_cells"]))
    L.append("- The order of effects mixes two readings, 'in every theory' and 'in quantum theory'; the second is carried as a condition and drawn dashed. Entries of the table obtained through a conditional arc are marked and not used as evidence.")
    L.append("- A frame shows one generalisation per node. The other generalisations are in the list of section 6 and in the panel of the node, not in the drawing.")
    L.append("- K44 and Q19 are stated for odd dimension and stabilizer measurements; K45 and K46 are definitions and add no information beyond naming the sub-cluster.")
    L.append("- Still not nodes: " + "; ".join(STILL_ABSENT) + ".")
    L.append("- The repository's concept paper (`paper/`) and the combined paper do not mention this round.")
    L.append("")
    return "\n".join(L)


# ----------------------------------------------------------------------------- page (v32.html): the page of v3.1 with families
CSS_32 = """
rect.fam{fill:var(--fc);fill-opacity:.055;stroke:var(--fc);stroke-opacity:.55;stroke-width:1;cursor:pointer;}
rect.fam.cond{stroke-dasharray:5 4;}
rect.fam.axiom{--fc:var(--t-axiom);} rect.fam.model{--fc:var(--t-model);} rect.fam.state{--fc:var(--t-state);} rect.fam.process{--fc:var(--t-process);}
rect.fam.witness{--fc:var(--t-witness);} rect.fam.effect{--fc:var(--t-effect);} rect.fam.task{--fc:var(--t-task);}
g.frames.off{display:none;}
.node text.fmark{font-family:var(--mono);font-size:9.5px;fill:var(--muted);}
ul.famtree{list-style:none;margin:8px 0 14px;padding:0;font-size:13.5px;max-width:110ch;}
ul.famtree li{padding:3px 0 3px 10px;border-left:2px solid var(--line);margin-bottom:1px;}
ul.famtree li.root{border-left-color:var(--accent);margin-top:9px;}
ul.famtree li.lone{border-left-color:transparent;color:var(--muted);}
ul.famtree .fr{font-family:var(--mono);font-size:11.5px;color:var(--muted);margin-right:6px;}
ul.famtree .fr.c{color:var(--c-par);}
details.fam{margin:10px 0;max-width:110ch;}
details.fam summary{cursor:pointer;font-weight:600;font-size:13.5px;}
table.mx.inc thead th{height:118px;}
table.mx.inc td.cnd{box-shadow:inset 0 0 0 2px var(--panel), inset 0 0 0 3px var(--fg);}
table.mx.inc tbody th{font-family:var(--body);font-size:12px;color:var(--fg);}
"""

SECTION_32 = """<section id="tab-families" class="sheet cat" hidden>
  <p class="note"><b>Families inside a layer.</b> A node can be a special case of another node of its own layer: an entangled state is discordant, a GHZ argument is a Bell violation, the CHSH functional is one facet of the marginal problem. The recorded edges that say so define an order in each layer. This tab lists, layer by layer, what is <b>recorded</b>, what <b>follows by composition</b>, what the evidence <b>refutes</b> (a model that shows one effect and not the other; a probe on which one cluster fires and the other is blind) and what remains a <b>candidate</b>: unrecorded, unrefuted, and true of every object that bears on it. A candidate is a question, not a result. In the graph the same order is drawn as nested frames.</p>
  <div class="mxctl">
    <label for="famsel" style="font-weight:600">Layer</label>
    <select id="famsel"></select>
  </div>
  <div id="famout"></div>
  <h3 class="sec">Models × effects</h3>
  <p class="note">Rows are models, columns effects in family order. <b>+</b> the model shows the effect, <b>−</b> it does not. Pale cells follow from the two orders: an effect of a sub-theory is an effect of the theory, and a model that lacks a general effect lacks its special cases. A cell with an inner ring depends on a condition. Empty cells are open. Click a cell for its source.</p>
  <div class="legend">
    <span><i class="v-fire">+</i>shows the effect</span>
    <span><i class="v-blind">−</i>does not</span>
    <span><i class="v-unk" style="border:1px solid var(--line)"></i>open</span>
    <span id="incstats"></span>
  </div>
  <div class="tblwrap"><table class="mx inc" id="incmx"></table></div>
  <div id="inccell" class="note" style="margin-top:12px">Click a cell.</div>
  <h3 class="sec">Sub-clusters named by the detection table</h3>
  <p class="note">A witness that fires for some states of a cluster and provably not for others splits the cluster in two: the states that fire and the rest. The table lists the tuples with records of this kind and, for every sub-cluster that is a node, its verdict on the same probe.</p>
  <div class="tblwrap"><table class="edges" id="refine"></table></div>
</section>

<section id="tab-hyper" class="sheet cat" hidden>"""

LAYOUT_32 = """const COLW = 226, BOXW = 190, BOXH = 40, ROWH = 53, TOP = 58, LEFT = 24, IND = 7, RIN = 3;
const FAM = DATA.families, INC = DATA.incidence;
COLS.forEach(c => { const o = FAM[c].order; byType[c].sort((a,b) => o.indexOf(a.id) - o.indexOf(b.id)); });
const DRAWN = new Set(); COLS.forEach(c => FAM[c].drawn.forEach(i => DRAWN.add(i)));
const W = LEFT*2 + COLS.length*COLW - (COLW-BOXW);
const pos = {}, frameRects = [];
let H = 0;
COLS.forEach((c,ci) => {
  const F = FAM[c], x0 = LEFT + ci*COLW;
  const lastOf = {}, topOf = {};
  F.frames.forEach(f => { const l = f.members[f.members.length-1]; (lastOf[l] = lastOf[l] || []).push(f); topOf[f.top] = f; });
  let y = TOP;
  F.order.forEach((id,i) => {
    const info = F.node[id], d = info.depth;
    if(i > 0 && info.gap) y += 12;
    if(topOf[id]) y += 5;
    pos[id] = {x: x0 + d*IND, y, w: BOXW - d*(IND+RIN), col: ci};
    y += BOXH;
    const ends = (lastOf[id] || []).slice().sort((a,b) => b.level - a.level);
    ends.forEach((f,k) => { f._bottom = y + 5 + k*5; });
    y += (ROWH - BOXH) + ends.length*5;
  });
  F.frames.forEach(f => frameRects.push({layer:c, f, x: x0 + f.level*IND - 5, y: pos[f.top].y - 5, w: BOXW - f.level*(IND+RIN) + 10, h: f._bottom - pos[f.top].y + 5}));
  H = Math.max(H, y);
});
H += 10;"""

FRAMES_32 = """const frameLayer = el("g", {class:"frames"}, svg);
frameRects.forEach(r => {
  const fr = el("rect", {x:r.x, y:r.y, width:r.w, height:r.h, rx:9, class:"fam " + r.layer + (r.f.cond ? " cond" : "")}, frameLayer);
  el("title", {}, fr).textContent = "Family of " + lab(r.f.top) + " (" + r.f.members.length + " nodes)" + (r.f.cond ? ": inside the enclosing frame under a condition, see the box" : "");
  fr.addEventListener("click", ev => { ev.stopPropagation(); selectNode(r.f.top); });
});

let seen = {};"""

PANEL_32 = """function condWord(F, t){
  if(t.indexOf("cond:") === 0){ const a = F.arcs.find(a => a.id === t.slice(5) && a.note); return a ? a.note : t; }
  return HG.scope_tokens[t] || t;
}
const idChip = i => hyperById[i] ? `<span class="chip lnk" data-hid="${esc(i)}">${esc(i)}</span>` : (edgeById[i] ? `<span class="chip lnk" data-eid="${esc(i)}">${esc(i)}</span>` : chip(i));
const ifTxt = (F, cs) => cs.length ? ` <span class="nt">if: ${cs.map(t => esc(condWord(F, t))).join("; ")}</span>` : "";
function familyHtml(id){
  const n = nodeById[id], F = FAM[n.type], fi = F.node[id];
  const rep = [id].concat(fi.equiv).sort((a,b) => F.order.indexOf(a) - F.order.indexOf(b))[0];
  const rows = [];
  if(fi.parent) rows.push(`<li>special case of ${nodeLink(fi.parent)} ${fi.via.map(idChip).join(" ")}${ifTxt(F, fi.cond)}</li>`);
  fi.equiv.forEach(x => rows.push(`<li>equivalent to ${nodeLink(x)}</li>`));
  fi.also.forEach(a => rows.push(`<li>also a special case of ${nodeLink(a.sup)} ${a.via.map(idChip).join(" ")}${ifTxt(F, a.cond)}</li>`));
  const kids = F.order.filter(x => F.node[x].parent === rep);
  if(kids.length) rows.push(`<li>generalises ${kids.map(x => nodeLink(x) + (F.node[x].cond.length ? ` <span class="nt">(conditionally)</span>` : "")).join(", ")}</li>`);
  const more = F.order.filter(x => F.node[x].also.some(a => a.sup === rep));
  if(more.length) rows.push(`<li>also generalises ${more.map(nodeLink).join(", ")}</li>`);
  let html = rows.length ? `<div class="psec"><h3>Family</h3><ul>${rows.join("")}</ul></div>` : "";
  if(n.type === "effect" || n.type === "model"){
    const other = n.type === "effect" ? INC.objects : INC.attributes;
    const key = x => n.type === "effect" ? x + "|" + id : id + "|" + x;
    const has = other.filter(x => INC.cells[key(x)] && INC.cells[key(x)][0] === "has"), lacks = other.filter(x => INC.cells[key(x)] && INC.cells[key(x)][0] === "lacks");
    const item = x => nodeLink(x) + (INC.cells[key(x)][3].length ? ` <span class="nt">(conditional)</span>` : (INC.cells[key(x)][1] ? "" : ` <span class="nt">(derived)</span>`));
    if(has.length || lacks.length) html += `<div class="psec"><h3>${n.type === "effect" ? "Models" : "Effects"} (table of the Families tab)</h3><ul>` +
      (has.length ? `<li>${n.type === "effect" ? "shown by" : "shows"}: ${has.map(item).join(", ")}</li>` : "") +
      (lacks.length ? `<li>${n.type === "effect" ? "absent in" : "lacks"}: ${lacks.map(item).join(", ")}</li>` : "") + `</ul></div>`;
  }
  return html;
}
function renderWelcome(){"""

TAB_32 = """/* ---------- families ---------- */
(function(){
  const sel = document.getElementById("famsel"), out = document.getElementById("famout");
  const NAMES = {axiom:"Axioms", model:"Models", state:"State clusters", process:"Process clusters", witness:"Witnesses", effect:"Effects", task:"Tasks"};
  COLS.forEach(c => { const o = document.createElement("option"); o.value = c; o.textContent = NAMES[c] + " (" + FAM[c].frames.filter(f => f.level === 0).length + " families)"; sel.appendChild(o); });
  const slab = x => esc(INC.short[x] || sh(x));
  const objTxt = o => o.split("|").map(slab).join(" · ");
  function render(){
    const c = sel.value, F = FAM[c], X = F.explore;
    const inside = new Set(); F.frames.forEach(f => f.members.forEach(m => inside.add(m)));
    let h = `<h3>${NAMES[c]}: the order of special cases</h3>`;
    h += `<p class="note">${F.order.length} nodes; ${F.arcs.length} recorded arcs; ${F.derived.length} further inclusions by composition; ${F.disjoint.length} disjoint pairs, ${F.disjoint.filter(d => !d.recorded).length} of them derived` +
      (X ? `. Exploration of the ${F.order.length*(F.order.length-1)} ordered pairs: ${X.recorded} recorded, ${X.derived} derived, ${X.refuted.length} refuted, ${X.candidates.length} candidates, ${X.undetermined} without evidence` : ``) + `.</p>`;
    if(!F.arcs.length) h += `<p class="note">No edge between two nodes of this layer states an inclusion.</p>`;
    h += `<ul class="famtree">` + F.order.filter(id => inside.has(id)).map(id => {
      const fi = F.node[id];
      const eq = fi.equiv.some(x => F.order.indexOf(x) < F.order.indexOf(id));
      const rel = eq ? `<span class="fr">≡</span>` : (fi.parent ? (fi.cond.length ? `<span class="fr c">⊂</span>` : `<span class="fr">⊂</span>`) : ``);
      const via = (fi.parent && !eq) ? " " + fi.via.map(idChip).join(" ") + ifTxt(F, fi.cond) : "";
      const also = fi.also.length ? ` <span class="nt">· also ⊂</span> ` + fi.also.map(a => nodeLink(a.sup) + " " + a.via.map(idChip).join(" ") + ifTxt(F, a.cond)).join("; ") : "";
      return `<li class="${fi.depth ? "" : "root"}" style="margin-left:${fi.depth*24}px">${rel}${nodeLink(id)}${via}${also}</li>`;
    }).join("") + `</ul>`;
    const lone = F.order.filter(id => !inside.has(id));
    if(lone.length && F.arcs.length) h += `<p class="note">Not in a family (${lone.length}): ${lone.map(nodeLink).join(", ")}.</p>`;
    if(F.derived.length) h += `<details class="fam"><summary>Inclusions that follow by composition (${F.derived.length})</summary><div class="tblwrap"><table class="edges"><thead><tr><th>SPECIAL CASE</th><th>OF</th><th>CHAIN</th><th>CONDITION</th></tr></thead><tbody>` +
      F.derived.map(d => `<tr><td>${nodeLink(d.sub)}</td><td>${nodeLink(d.sup)}</td><td>${d.via.map(idChip).join(" ")}</td><td class="nt">${d.cond.map(t => esc(condWord(F, t))).join("; ")}</td></tr>`).join("") + `</tbody></table></div></details>`;
    if(F.disjoint.length) h += `<details class="fam"><summary>Disjoint pairs (${F.disjoint.length})</summary><div class="tblwrap"><table class="edges"><thead><tr><th>PAIR</th><th>BY</th><th>CONDITION</th><th></th></tr></thead><tbody>` +
      F.disjoint.map(d => `<tr><td>${nodeLink(d.a)} ⊥ ${nodeLink(d.b)}</td><td>${d.by.map(idChip).join(" ")}</td><td class="nt">${d.cond.map(t => esc(condWord(F, t))).join("; ")}</td><td>${d.recorded ? chip("recorded") : chip("derived", "k-der")}</td></tr>`).join("") + `</tbody></table></div></details>`;
    if(X){
      h += `<details class="fam"${X.candidates.length ? " open" : ""}><summary>Candidates: not recorded, not derived, not refuted (${X.candidates.length})</summary>` + (X.candidates.length ?
        `<div class="tblwrap"><table class="edges"><thead><tr><th>IS</th><th>A SPECIAL CASE OF ?</th><th>STATUS</th><th>SUPPORT</th></tr></thead><tbody>` +
        X.candidates.slice().sort((a,b) => (a.theory ? 1 : 0) - (b.theory ? 1 : 0)).map(k => `<tr><td>${nodeLink(k.sub)}</td><td>${nodeLink(k.sup)}</td><td>${k.theory ? chip("holds for theories", "k-def") : chip("open", "k-opn")}</td><td class="nt">${k.support} ${c === "effect" ? "models" : "probes"}: ${k.objects.map(objTxt).join("; ")}${k.support > k.objects.length ? " …" : ""}</td></tr>`).join("") + `</tbody></table></div>` +
        (c === "effect" ? `<p class="note">${esc(DATA.gaps.find(g => g[0].indexOf("SG13") === 0)[2].split(" would refute it. ")[1] || "")}</p>` : ``)
        : `<p class="note">None survives.</p>`) + `</details>`;
      h += `<details class="fam"><summary>Refuted inclusions (${X.refuted.length})</summary><div class="tblwrap"><table class="edges"><thead><tr><th>NOT A SPECIAL CASE</th><th>OF</th><th>REFUTED BY</th></tr></thead><tbody>` +
        X.refuted.map(r => `<tr><td>${nodeLink(r.sub)}</td><td>${nodeLink(r.sup)}</td><td>${r.how === "object" ? (c === "effect" ? "the model " + nodeLink(r.by) + ", which shows the first and not the second" : "the probe " + objTxt(r.by) + ": the first fires, the second is blind") + (r.n > 1 ? ` <span class="nt">(and ${r.n - 1} more)</span>` : "") : (r.how === "edge" ? "the recorded counterexample " + idChip(r.by) : "the exclusion " + idChip(r.by))}</td></tr>`).join("") + `</tbody></table></div></details>`;
    }
    if(F.not_admitted.length) h += `<details class="fam"><summary>Same-layer edges that are not read as inclusions (${F.not_admitted.length})</summary><ul>` + F.not_admitted.map(([i, why]) => `<li>${idChip(i)} ${esc(why)}</li>`).join("") + `</ul></details>`;
    if(F.clashes.length) h += `<details class="fam"><summary>Conditional inclusions next to a recorded counterexample (${F.clashes.length})</summary><ul>` + F.clashes.map(k => `<li>${nodeLink(k.sub)} ⊂ ${nodeLink(k.sup)} via ${k.via.map(idChip).join(" ")}${ifTxt(F, k.cond)}; counterexample without the condition: ${k.by.map(idChip).join(" ")}</li>`).join("") + `</ul></details>`;
    out.innerHTML = h;
    bindLinks(out);
  }
  sel.addEventListener("change", render);
  sel.value = "effect";
  render();

  /* model x effect table */
  const mx = document.getElementById("incmx"), note = document.getElementById("inccell");
  const ms = FAM.model.order, es = FAM.effect.order;
  let stored = 0, derived = 0;
  let h = `<thead><tr><th></th>` + es.map(a => `<th>${slab(a)}</th>`).join("") + `</tr></thead><tbody>`;
  ms.forEach(m => {
    h += `<tr><th>${"· ".repeat(FAM.model.node[m].depth)}${slab(m)}</th>`;
    es.forEach(a => {
      const cl = INC.cells[m + "|" + a];
      if(cl){ if(cl[1]) stored++; else derived++; }
      h += cl ? `<td class="${cl[0] === "has" ? "v-fire" : "v-blind"}${cl[1] ? "" : " derived"}${cl[3].length ? " cnd" : ""}" data-m="${m}" data-a="${a}" role="button" tabindex="0" aria-label="${esc(lab(m))}, ${esc(lab(a))}: ${cl[0]}">${cl[0] === "has" ? "+" : "−"}</td>`
              : `<td class="v-unk" data-m="${m}" data-a="${a}" role="button" tabindex="0" aria-label="${esc(lab(m))}, ${esc(lab(a))}: open"></td>`;
    });
    h += `</tr>`;
  });
  mx.innerHTML = h + `</tbody>`;
  document.getElementById("incstats").textContent = stored + " recorded, " + derived + " derived, " + (ms.length*es.length - stored - derived) + " of " + (ms.length*es.length) + " open";
  mx.querySelectorAll("td").forEach(td => {
    const show = () => {
      mx.querySelectorAll("td.cur").forEach(x => x.classList.remove("cur"));
      td.classList.add("cur");
      const m = td.getAttribute("data-m"), a = td.getAttribute("data-a"), cl = INC.cells[m + "|" + a];
      if(!cl){ note.innerHTML = `<b>${nodeLink(m)} and ${nodeLink(a)}: open.</b> No record and no rule gives an entry. Exactly one of "some experiment of the model shows the effect" and "none does" is true.`; bindLinks(note); return; }
      const src = cl[2][0] === "def" ? "by the convention for the row of quantum theory (every effect of the network except superquantum correlations, third-order interference and causal-inequality violations)" : "recorded by " + idChip(cl[2][0]);
      const chain = cl[2].slice(1);
      note.innerHTML = `<b>${nodeLink(m)} ${cl[0] === "has" ? "shows" : "does not show"} ${nodeLink(a)}.</b> ` +
        (cl[1] ? src.charAt(0).toUpperCase() + src.slice(1) + "." : "Derived: " + src + (chain.length ? ", carried along " + chain.map(idChip).join(" ") : "") + ".") +
        (cl[3].length ? ` <span class="nt">Condition: ${cl[3].map(t => esc(condWord(FAM.effect, t))).join("; ")}.</span>` : "");
      bindLinks(note);
    };
    td.addEventListener("click", show);
    td.addEventListener("keydown", ev => { if(ev.key === "Enter" || ev.key === " "){ ev.preventDefault(); show(); } });
  });

  /* refinement */
  const VW = {fires_all:"fires on every state", fires:"fires for some state", blind:"blind", hidden:"hidden", mixed:"mixed", not_always:"does not always fire", uncharted:"uncharted", split:"split"};
  const rf = document.getElementById("refine");
  rf.innerHTML = `<thead><tr><th>CLUSTER</th><th>PROBE</th><th>RECORDS</th><th>SUB-CLUSTERS THAT ARE NODES</th></tr></thead><tbody>` +
    DATA.refine.map(r => `<tr><td>${nodeLink(r.s)}<br>${chip(VW[r.cls], "k-par")}</td><td>${nodeLink(r.p)} → ${nodeLink(r.w)} ${scopeChips(r.scope)}</td><td>${r.by.map(idChip).join(" ")}</td>
      <td>${r.subs.length ? r.subs.map(([x, k]) => `${nodeLink(x)}: ${chip(VW[k], k === "fires_all" || k === "fires" ? "k-thm" : (k === "blind" || k === "hidden" ? "k-cex" : ""))}`).join("<br>") : `<span class="nt">none: the sub-clusters have no node</span>`}</td></tr>`).join("") + `</tbody>`;
  bindLinks(rf);
})();

/* ---------- tabs ---------- */"""


def patch_template(tpl):
    """tpl: the template after round5.patch_template."""
    def rep(old, new, count=1):
        nonlocal tpl
        assert tpl.count(old) == count, (tpl.count(old), old[:70])
        tpl = tpl.replace(old, new)

    rep("<title>Nonclassicality Hypergraph 3.1</title>", "<title>Nonclassicality Hypergraph 3.2</title>")
    rep("<h1>Nonclassicality Network III.1: probability structure</h1>", "<h1>Nonclassicality Network III.2: families inside the layers</h1>")
    a = tpl.index('<p class="sub">'); b = tpl.index("</p>", a) + 4
    tpl = tpl[:a] + ('<p class="sub">Version 3.2 adds two things to version 3.1. <b>Nodes</b>: the sixteen notions that the audit of version 3.1 found missing '
                     '(uncertainty relations, GHZ and Hardy arguments, monogamy, teleportation and dense coding, pre- and post-selection paradoxes, P-function nonclassicality, '
                     'Hong-Ou-Mandel interference, indefinite causal order, Wigner\'s friend, self-testing, reference frames, Landauer and fluctuation theorems, the Zeno effect, '
                     'geometric phases, catalysis, consistent histories) and eight sub-clusters of the state layer. <b>Families</b>: inside each layer a tinted frame encloses a general notion '
                     'and its special cases, and the <b>Families</b> tab lists what is recorded, what follows by composition, what the evidence refutes and what remains a candidate. '
                     'New boxes have a dashed outline; the switch <b>only round 6</b> shows the additions alone. Versions 3.0 and 3.1 and pages 1 to 2.6 are unchanged.</p>') + tpl[b:]
    rep('.node.new rect.box{stroke:var(--accent);stroke-dasharray:5 3;}', '.node.new rect.box{stroke:var(--accent);stroke-dasharray:5 3;}' + CSS_32)
    rep('    <button role="tab" aria-selected="false" data-tab="algebra">Witness algebra</button>',
        '    <button role="tab" aria-selected="false" data-tab="families">Families</button>\n    <button role="tab" aria-selected="false" data-tab="algebra">Witness algebra</button>')
    rep('<label class="fl sep"><input type="checkbox" id="f-new"><b>only round 5</b>&nbsp;(v3.1)</label>',
        '<label class="fl sep"><input type="checkbox" id="f-fam" checked><b>families</b>&nbsp;(frames)</label>\n    <label class="fl sep"><input type="checkbox" id="f-new"><b>only round 6</b>&nbsp;(v3.2)</label>')
    rep('are the former witness records turned into edges.</p>',
        'are the former witness records turned into edges. <b>Families.</b> A tinted frame is a family inside a layer: the box at its top is the general notion, the boxes inside it are its special cases, '
        'and frames nest. A dashed frame, or the mark <b>if</b> in a box, means that the inclusion holds under a condition, which the panel of the box states; <b>≡</b> marks an equivalent notion. '
        'The edge that a frame stands for is not drawn as a curve unless one of its ends is selected. Untick <b>families</b> to see the curves instead.</p>')
    rep('<section id="tab-hyper" class="sheet cat" hidden>', SECTION_32)
    rep('<p class="note">The binary edges: the 156 of v2.6, unchanged, and the 45 of round 5 (group PS, first).',
        '<p class="note">The binary edges: the 156 of v2.6, unchanged, the 45 of round 5 (group PS) and the %d of round 6 (group AU, first).' % len(EDGES))
    rep('references and, for round 5, how the statement was verified.', 'references and, for rounds 5 and 6, how the statement was verified.')
    rep('and the cards of round 5 (H3, H4, H5, SG10, SG11, SG12).</p>', 'the cards of round 5 (H3, H4, H5, SG10, SG11, SG12) and the cards of round 6 (H6 to H9, SG13, SG14, SG15).</p>')
    rep('fetch("hypergraph_v3.1.json")', 'fetch("hypergraph_v3.2.json")')
    rep("The data file hypergraph_v3.1.json could not be loaded.", "The data file hypergraph_v3.2.json could not be loaded.")
    rep('const names = {PS:"PS', 'const names = {AU:"AU · Round 6: the notions of the audit, sub-clusters of states, and edges found by the exploration (%s)", PS:"PS' % DATE)
    rep('const PRESETS = [', 'const PRESETS = [' + ",".join("[" + ",".join('"%s"' % x for x in p) + "]" for p in PRESETS) + ',')
    rep("let showBin = true, showHyp = true, onlyNew = false;", "let showBin = true, showHyp = true, onlyNew = false, famOn = true;")
    rep("(onlyNew && e.round !== 5)", "(onlyNew && e.round !== 6)")
    rep("(onlyNew && h.round !== 5)", "(onlyNew && h.round !== 6)")
    rep('    if(cb.id === "f-new") onlyNew = cb.checked;', '    if(cb.id === "f-new") onlyNew = cb.checked;\n    if(cb.id === "f-fam"){ famOn = cb.checked; frameLayer.classList.toggle("off", !famOn); }')
    rep('(n.round === 5 ? " new" : "")', '(n.round === 6 ? " new" : "")')
    rep("added in round 5).", "added in rounds 5 and 6). Inside a layer, a <b>frame</b> groups a general notion with its special cases.")
    # layout: family order, indentation, frames
    rep("""const COLW = 206, BOXW = 174, BOXH = 40, ROWH = 53, TOP = 58, LEFT = 24;
const maxRows = Math.max(...COLS.map(c => byType[c].length));
const W = LEFT*2 + COLS.length*COLW - (COLW-BOXW);
const H = TOP + maxRows*ROWH + 10;
const pos = {};
COLS.forEach((c,ci) => byType[c].forEach((n,i) => { pos[n.id] = {x: LEFT + ci*COLW, y: TOP + i*ROWH, col: ci}; }));""", LAYOUT_32)
    rep("let seen = {};", FRAMES_32)
    rep("""    const x = a.x + BOXW, key = aId + "|" + bId;""", """    const xa = a.x + a.w, xb = b.x + b.w, x = Math.max(xa, xb), key = aId + "|" + bId;""")
    rep("""    return `M ${x} ${ay} C ${x+bulge} ${ay}, ${x+bulge} ${by}, ${x} ${by}`;""", """    return `M ${xa} ${ay} C ${x+bulge} ${ay}, ${x+bulge} ${by}, ${xb} ${by}`;""")
    rep("""    const sx = a.x + BOXW, tx = b.x, mx = (sx+tx)/2;""", """    const sx = a.x + a.w, tx = b.x, mx = (sx+tx)/2;""")
    rep("""  const sx = a.x, tx = b.x + BOXW, mx = (sx+tx)/2;""", """  const sx = a.x, tx = b.x + b.w, mx = (sx+tx)/2;""")
    rep("""  const nx = (p.x + BOXW/2) < jx ? p.x + BOXW : p.x;""", """  const nx = (p.x + p.w/2) < jx ? p.x + p.w : p.x;""")
    rep("""  el("rect", {class:"box", width:BOXW, height:BOXH, rx:7}, g);""", """  el("rect", {class:"box", width:p.w, height:BOXH, rx:7}, g);""")
    rep("""  const lines = wrap2(n.label, 25);
  lines.forEach((ln,i) => { el("text", {x:12, y: lines.length===1 ? 24 : 17 + i*14}, g).textContent = ln; });""",
        """  const lines = wrap2(n.label, Math.max(12, Math.floor((p.w - 14) / 6.4)));
  lines.forEach((ln,i) => { el("text", {x:12, y: lines.length===1 ? 24 : 17 + i*14}, g).textContent = ln; });
  const fi = FAM[n.type].node[n.id], fo = FAM[n.type].order;
  const mark = fi.equiv.some(x => fo.indexOf(x) < fo.indexOf(n.id)) ? "≡" : (fi.parent && fi.cond.length ? "if" : "");
  if(mark) el("text", {x:p.w - 6, y:11, class:"fmark", "text-anchor":"end"}, g).textContent = mark;""")
    rep("""    const hid = statusFiltered(e);
    p.classList.toggle("hidden-e", hid);""", """    const hot0 = (selNode && (e.source === selNode || e.target === selNode)) || (selEdgeObj && e.id === selEdgeObj.id);
    const hid = statusFiltered(e) || (famOn && DRAWN.has(e.id) && !hot0);
    p.classList.toggle("hidden-e", hid);""")
    rep("""    <p class="def">${esc(n.def)}</p>`;
  const wd = DATA.witnesses[id];""", """    <p class="def">${esc(n.def)}</p>`;
  html += familyHtml(id);
  const wd = DATA.witnesses[id];""")
    rep("function renderWelcome(){", PANEL_32)
    rep('["graph","algebra","hyper","paths","edges","gaps"]', '["graph","families","algebra","hyper","paths","edges","gaps"]')
    rep("/* ---------- tabs ---------- */", TAB_32)
    return tpl
