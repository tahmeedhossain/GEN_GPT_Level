#!/usr/bin/env python3
"""check_round5.py - numerical checks of the statements derived in round 5 (version 3.1).

Every statement marked "derived" among the round-5 edges and hyperedges has an elementary proof,
given with the record.  This script evaluates each of them on explicit or random instances, so that
an algebra slip would show up.  It needs numpy only.

Run from the repository root:  python3 tools/check_round5.py
"""
import itertools, sys
import numpy as np

rng = np.random.default_rng(20261129)
TOL = 1e-10
RESULTS = []


def check(name, ok, detail=""):
    RESULTS.append((name, bool(ok), detail))
    print(("PASS  " if ok else "FAIL  ") + name + (("   [" + detail + "]") if detail else ""))


# ----------------------------------------------------------------------------- helpers
def rand_state(d, rank=None):
    r = rank or d
    a = rng.normal(size=(d, r)) + 1j * rng.normal(size=(d, r))
    rho = a @ a.conj().T
    return rho / np.trace(rho).real


def rand_unitary(d):
    a = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))
    q, r = np.linalg.qr(a)
    return q * (np.diag(r) / abs(np.diag(r)))


def basis_projectors(U):
    return [np.outer(U[:, k], U[:, k].conj()) for k in range(U.shape[0])]


def rand_dichotomic(d):
    """Sharp observable with eigenvalues +1/-1, both eigenspaces non-trivial."""
    U = rand_unitary(d)
    k = rng.integers(1, d)
    s = np.array([1.0] * k + [-1.0] * (d - k))
    return (U * s) @ U.conj().T


def proj_pm(Q):
    d = Q.shape[0]
    return {+1: (np.eye(d) + Q) / 2, -1: (np.eye(d) - Q) / 2}


def seq_corr(rho, Qa, Qb):
    """Correlator of a sharp dichotomic measurement of Qa followed by Qb, Lueders update."""
    Pa, Pb = proj_pm(Qa), proj_pm(Qb)
    return sum(a * b * np.trace(Pb[b] @ Pa[a] @ rho @ Pa[a]).real for a in (1, -1) for b in (1, -1))


def lg_values(c12, c23, c13):
    """The four three-time Leggett-Garg expressions; macrorealism requires each to be >= 0."""
    return [1 + s12 * c12 + s23 * c23 + s12 * s23 * c13 for s12 in (1, -1) for s23 in (1, -1)]


def dephase(rho, projs):
    return sum(P @ rho @ P for P in projs)


I2 = np.eye(2)
SX = np.array([[0, 1], [1, 0]], dtype=complex)
SY = np.array([[0, -1j], [1j, 0]])
SZ = np.array([[1, 0], [0, -1]], dtype=complex)


def spin(n):
    return n[0] * SX + n[1] * SY + n[2] * SZ


# ----------------------------------------------------------------------------- 1. law of total probability
def t_ltp():
    worst = 0
    for d in (2, 3, 5):
        rho = rand_state(d)
        A, B = basis_projectors(rand_unitary(d)), basis_projectors(rand_unitary(d))
        for Pb in B:
            delta = np.trace(Pb @ rho).real - sum(np.trace(Pb @ Pa @ rho @ Pa).real for Pa in A)
            formula = np.trace(Pb @ (rho - dephase(rho, A))).real
            worst = max(worst, abs(delta - formula))
            kd_marg = sum(np.trace(Pb @ Pa @ rho) for Pa in A)
            worst = max(worst, abs(kd_marg - np.trace(Pb @ rho)))
    check("PS8/K30  delta(b) = Tr[P_b (rho - dephased rho)] and sum_a KD(a,b) = p(b)", worst < TOL, "max error %.1e" % worst)
    # incoherent state: no violation for any second measurement
    d = 4
    A = basis_projectors(rand_unitary(d))
    rho = sum(p * P for p, P in zip(rng.dirichlet(np.ones(d)), A))
    worst = max(abs(np.trace(Pb @ (rho - dephase(rho, A))).real) for _ in range(20) for Pb in basis_projectors(rand_unitary(d)))
    check("PS8  a state commuting with the first measurement shows no two-time violation", worst < TOL, "max |delta| %.1e" % worst)
    # |+>, A = Z, B = X
    plus = np.array([1, 1]) / np.sqrt(2)
    rho = np.outer(plus, plus.conj())
    Z = [np.diag([1.0, 0]), np.diag([0, 1.0])]
    X = [np.outer(v, v.conj()) for v in (plus, np.array([1, -1]) / np.sqrt(2))]
    KD = np.array([[np.trace(Pb @ Pa @ rho) for Pb in X] for Pa in Z])
    delta = np.trace(X[0] @ rho).real - sum(np.trace(X[0] @ Pa @ rho @ Pa).real for Pa in Z)
    ok = np.allclose(KD, [[0.5, 0], [0.5, 0]]) and abs(delta - 0.5) < TOL
    check("PS13  |+>, Z then X: Kirkwood-Dirac distribution (1/2, 0; 1/2, 0) is a probability, delta(+) = 1/2", ok)
    # with the second basis free, KD nonpositivity exists iff the state is coherent in the first basis
    rho = rand_state(3)
    A = basis_projectors(np.eye(3, dtype=complex))
    b = (np.array([1, np.exp(0.7j), 0]) / np.sqrt(2))
    q = np.vdot(b, A[0] @ rho @ b)
    check("PS13  coherent in the first basis => some second basis gives a non-real KD entry", abs(q.imag) > 1e-6, "Im Q = %.3f" % q.imag)
    # a nonpositive two-basis KD distribution never occurs for a state that commutes with the first basis, hence PS12
    bad = 0
    for _ in range(300):
        d = int(rng.integers(2, 5))
        rho = rand_state(d)
        A, B = basis_projectors(rand_unitary(d)), basis_projectors(rand_unitary(d))
        rho_inc = dephase(rho, A)
        kd = np.array([[np.trace(Pb @ Pa @ rho_inc) for Pb in B] for Pa in A])
        bad += (kd.real.min() < -1e-12) or (abs(kd.imag).max() > 1e-12)
    check("PS12  a state that commutes with the first basis has a nonnegative Kirkwood-Dirac distribution (300 random cases)", bad == 0)


# ----------------------------------------------------------------------------- 2. interference
def t_interference():
    d = 4
    rho = rand_state(d)
    A = basis_projectors(rand_unitary(d))[:3]            # three paths; the fourth dimension is a sink
    A.append(np.eye(d) - sum(A))
    Pb = basis_projectors(rand_unitary(d))[0]
    def P(S):
        Pi = sum(A[a] for a in S)
        return np.trace(Pb @ Pi @ rho @ Pi).real
    full = (0, 1, 2, 3)
    delta = P(full) - sum(P((a,)) for a in full)
    pair = sum(P((a, b)) - P((a,)) - P((b,)) for a, b in itertools.combinations(full, 2))
    i3 = P((0, 1, 2)) - P((0, 1)) - P((0, 2)) - P((1, 2)) + P((0,)) + P((1,)) + P((2,))
    check("PS4  delta(b) = sum over pairs of the second-order interference terms I2", abs(delta - pair) < TOL, "%.3e" % abs(delta - pair))
    check("L9   Born rule + blocking by projection: third-order term I3 = 0", abs(i3) < TOL, "I3 = %.1e" % i3)


# ----------------------------------------------------------------------------- 3. Leggett-Garg, sharp measurements
def t_lg():
    worst = 0
    for d in (2, 3, 4):
        rho = rand_state(d)
        Qa, Qb = rand_dichotomic(d), rand_dichotomic(d)
        worst = max(worst, abs(seq_corr(rho, Qa, Qb) - np.trace(rho @ (Qa @ Qb + Qb @ Qa)).real / 2))
    check("K31  sequential correlator of sharp dichotomic observables = <{Qa,Qb}>/2", worst < TOL, "max error %.1e" % worst)
    ns = [np.array([np.sin(t), 0, np.cos(t)]) for t in (0, np.pi / 3, 2 * np.pi / 3)]
    Q = [spin(n) for n in ns]
    ks = []
    for rho in [rand_state(2) for _ in range(5)] + [I2 / 2]:
        ks.append(seq_corr(rho, Q[0], Q[1]) + seq_corr(rho, Q[1], Q[2]) - seq_corr(rho, Q[0], Q[2]))
    check("K31  qubit, axes 60 degrees apart: K3 = 3/2 for every state, the maximally mixed one included", np.allclose(ks, 1.5), "K3 values %s" % np.round(ks, 6))
    # embedding into a larger system: Q_i = (n_i . sigma) on a two-dimensional subspace, identity elsewhere
    ok, detail = True, []
    for d in (3, 5):
        Qd = []
        for n in ns:
            M = np.eye(d, dtype=complex)
            M[:2, :2] = spin(n)
            Qd.append(M)
        for _ in range(4):
            rho = rand_state(d)
            p2 = rho[0, 0].real + rho[1, 1].real
            k3 = seq_corr(rho, Qd[0], Qd[1]) + seq_corr(rho, Qd[1], Qd[2]) - seq_corr(rho, Qd[0], Qd[2])
            ok &= abs(k3 - (1 + p2 / 2)) < 1e-9
            detail.append("%.3f" % k3)
    check("K31  dimension d > 2: K3 = 1 + p/2 > 1 with p the weight in the chosen two-dimensional subspace", ok, "K3 " + " ".join(detail))
    # two-time Leggett-Garg inequalities <=> real part of the Kirkwood-Dirac distribution
    rho, Qa, Qb = rand_state(2), rand_dichotomic(2), rand_dichotomic(2)
    Pa, Pb = proj_pm(Qa), proj_pm(Qb)
    worst = 0
    for a in (1, -1):
        for b in (1, -1):
            lhs = 1 + a * np.trace(rho @ Qa).real + b * np.trace(rho @ Qb).real + a * b * seq_corr(rho, Qa, Qb)
            worst = max(worst, abs(lhs - 4 * np.trace(Pb[b] @ Pa[a] @ rho).real))
    check("PS34  two-time Leggett-Garg expression = 4 Re KD(a,b)  (Halliwell 2016)", worst < TOL, "max error %.1e" % worst)
    # three-time sequence KD: its real part has the Lueders correlators as pair correlators
    d = 3
    rho = rand_state(d)
    Qs = [rand_dichotomic(d) for _ in range(3)]
    Ps = [proj_pm(Qi) for Qi in Qs]
    kd3 = {(a, b, c): np.trace(Ps[2][c] @ Ps[1][b] @ Ps[0][a] @ rho) for a in (1, -1) for b in (1, -1) for c in (1, -1)}
    c12 = sum(a * b * v.real for (a, b, c), v in kd3.items())
    c23 = sum(b * c * v.real for (a, b, c), v in kd3.items())
    c13 = sum(a * c * v.real for (a, b, c), v in kd3.items())
    err = max(abs(c12 - seq_corr(rho, Qs[0], Qs[1])), abs(c23 - seq_corr(rho, Qs[1], Qs[2])), abs(c13 - seq_corr(rho, Qs[0], Qs[2])))
    check("PS34  Re of the three-time KD distribution reproduces the three sequential correlators", err < TOL and abs(sum(kd3.values()) - 1) < TOL, "max error %.1e" % err)
    # maximally mixed qubit: pair KD distributions nonnegative, three-time KD has a negative entry, K3 = 3/2
    rho = I2 / 2
    Ps = [proj_pm(Qi) for Qi in Q]
    pair_min = min(np.trace(Ps[j][b] @ Ps[i][a] @ rho).real for i, j in ((0, 1), (1, 2), (0, 2)) for a in (1, -1) for b in (1, -1))
    tri = [np.trace(Ps[2][c] @ Ps[1][b] @ Ps[0][a] @ rho) for a in (1, -1) for b in (1, -1) for c in (1, -1)]
    ok = pair_min > 0.124 and abs(min(v.real for v in tri) + 1 / 16) < 1e-9
    check("PS34  maximally mixed qubit: pair KD entries >= 1/8, three-time KD has a negative real part (%.4f)" % min(v.real for v in tri), ok,
          "pair minimum %.4f" % pair_min)
    # a violated three-time inequality forces a negative real part of the three-time KD distribution
    viol = neg = 0
    for _ in range(400):
        d = int(rng.integers(2, 4))
        rho = rand_state(d)
        Qs = [rand_dichotomic(d) for _ in range(3)]
        Ps = [proj_pm(Qi) for Qi in Qs]
        L = lg_values(seq_corr(rho, Qs[0], Qs[1]), seq_corr(rho, Qs[1], Qs[2]), seq_corr(rho, Qs[0], Qs[2]))
        m = min(np.trace(Ps[2][c] @ Ps[1][b] @ Ps[0][a] @ rho).real for a in (1, -1) for b in (1, -1) for c in (1, -1))
        if min(L) < -1e-9:
            viol += 1
            neg += m < -1e-12
    check("PS34  random instances: every violated Leggett-Garg inequality comes with a negative Re KD entry", viol > 0 and viol == neg, "%d violations, %d with negativity" % (viol, neg))


# ----------------------------------------------------------------------------- 4. no-signalling in time, three times
def t_nsit3():
    def defects(rho, Qs):
        P = [proj_pm(Qi) for Qi in Qs]
        d1 = d2 = 0.0
        for a in (1, -1):
            for c in (1, -1):
                p13 = np.trace(P[2][c] @ P[0][a] @ rho @ P[0][a]).real
                p123 = sum(np.trace(P[2][c] @ P[1][b] @ P[0][a] @ rho @ P[0][a] @ P[1][b]).real for b in (1, -1))
                d1 = max(d1, abs(p13 - p123))                       # NSIT 1(2)3
        for b in (1, -1):
            for c in (1, -1):
                p23 = np.trace(P[2][c] @ P[1][b] @ rho @ P[1][b]).real
                p123 = sum(np.trace(P[2][c] @ P[1][b] @ P[0][a] @ rho @ P[0][a] @ P[1][b]).real for a in (1, -1))
                d2 = max(d2, abs(p23 - p123))                       # NSIT (1)23
        return d1, d2
    ns = [np.array([np.sin(t), 0, np.cos(t)]) for t in (0, np.pi / 3, 2 * np.pi / 3)]
    d1, d2 = defects(I2 / 2, [spin(n) for n in ns])
    check("K31/PS32  maximally mixed qubit: the three-time condition NSIT 1(2)3 is violated (defect %.3f); NSIT (1)23 holds (%.1e)" % (d1, d2), d1 > 0.1 and d2 < TOL)
    bad = tot = 0
    for _ in range(600):
        d = int(rng.integers(2, 4))
        rho = rand_state(d)
        Qs = [rand_dichotomic(d) for _ in range(3)]
        L = lg_values(seq_corr(rho, Qs[0], Qs[1]), seq_corr(rho, Qs[1], Qs[2]), seq_corr(rho, Qs[0], Qs[2]))
        if min(L) < -1e-9:
            tot += 1
            bad += max(defects(rho, Qs)) < 1e-9
    check("PS25/PS32  random instances: a violated Leggett-Garg inequality never comes with all NSIT conditions satisfied", tot > 0 and bad == 0, "%d violations checked" % tot)
    # commuting triple: nothing fires
    d = 4
    U = rand_unitary(d)
    Qs = [(U * np.array(s)) @ U.conj().T for s in ([1, 1, -1, -1], [1, -1, 1, -1], [1, -1, -1, 1])]
    rho = rand_state(d)
    L = lg_values(seq_corr(rho, Qs[0], Qs[1]), seq_corr(rho, Qs[1], Qs[2]), seq_corr(rho, Qs[0], Qs[2]))
    check("REQ.LGI/REQ.NSIT/PS36  commuting sharp observables: all Leggett-Garg expressions >= 0 and no signalling in time", min(L) > -TOL and max(defects(rho, Qs)) < TOL)


# ----------------------------------------------------------------------------- 5. disturbance and joint measurability
def t_disturbance():
    d = 3
    A, B = basis_projectors(rand_unitary(d)), basis_projectors(rand_unitary(d))
    worst = max(np.linalg.norm(sum(Pa @ Pb @ Pa for Pa in A) - Pb) for Pb in B)
    check("PS9  two non-commuting sharp measurements: the Lueders instrument of the first disturbs the second", worst > 1e-3, "norm %.3f" % worst)
    # a non-disturbing instrument gives a joint measurement G(a,b) = I_a^*(B_b): unsharp, commuting example
    U = rand_unitary(d)
    wE, wF = rng.dirichlet(np.ones(3), size=d).T, rng.dirichlet(np.ones(3), size=d).T   # w[k, i]: weight of outcome k on basis vector i
    E = [(U * wE[k]) @ U.conj().T for k in range(3)]
    F = [(U * wF[k]) @ U.conj().T for k in range(3)]
    sq = [(U * np.sqrt(wE[k])) @ U.conj().T for k in range(3)]            # Lueders instrument of E: rho -> sq rho sq
    G = [[sa @ f @ sa for f in F] for sa in sq]
    ok = all(np.allclose(sum(G[a][b] for a in range(3)), F[b]) for b in range(3)) and all(np.allclose(sum(G[a][b] for b in range(3)), E[a]) for a in range(3))
    ok &= all(np.linalg.eigvalsh(G[a][b]).min() > -1e-12 for a in range(3) for b in range(3))
    check("PS9  non-disturbing instrument => joint measurement G(a,b) = I_a^*(B_b) with both marginals", ok)


# ----------------------------------------------------------------------------- 6. Spekkens toy bit
def t_toy():
    # ontic states 0..3; epistemic states are uniform on a pair; a measurement is a partition into two pairs.
    # update: the ontic state is re-randomised inside the cell that was found (knowledge balance)
    parts = {"z": [(0, 1), (2, 3)], "x": [(0, 2), (1, 3)], "y": [(0, 3), (1, 2)]}
    def measure(dist, m):
        out = []
        for cell in parts[m]:
            p = sum(dist[i] for i in cell)
            post = np.zeros(4)
            if p > 0:
                post[list(cell)] = 0.5
            out.append((p, post))
        return out
    states = []
    for m in parts:
        for cell in parts[m]:
            v = np.zeros(4); v[list(cell)] = 0.5; states.append(v)
    states.append(np.ones(4) / 4)
    worst_nsit, min_L = 0.0, 9.0
    for st in states:
        for m1 in parts:
            for m2 in parts:
                direct = [p for p, _ in measure(st, m2)]
                after = [sum(p1 * measure(post, m2)[k][0] for p1, post in measure(st, m1)) for k in range(2)]
                worst_nsit = max(worst_nsit, max(abs(a - b) for a, b in zip(direct, after)))
        def corr(ma, mb):
            return sum((1 if i == 0 else -1) * (1 if j == 0 else -1) * p1 * measure(post, mb)[j][0] for i, (p1, post) in enumerate(measure(st, ma)) for j in range(2))
        for m1, m2, m3 in itertools.product(parts, repeat=3):
            min_L = min(min_L, min(lg_values(corr(m1, m2), corr(m2, m3), corr(m1, m3))))
    check("PS7/PS33/PS40  toy bit: signalling in time (defect %.2f) and no violated three-time Leggett-Garg inequality (minimum %.2f)" % (worst_nsit, min_L),
          abs(worst_nsit - 0.5) < TOL and min_L > -TOL)


# ----------------------------------------------------------------------------- 7. Pauli observables on stabilizer and magic states
def pauli_table(n):
    """All n-qubit Pauli operators as matrices, with the table of products of commuting pairs."""
    singles = [I2, SX, SY, SZ]
    labels = list(itertools.product(range(4), repeat=n))
    mats = []
    for lab in labels:
        M = np.array([[1.0 + 0j]])
        for k in lab:
            M = np.kron(M, singles[k])
        mats.append(M)
    N = len(mats)
    comm = np.zeros((N, N), dtype=bool)
    prod = np.zeros((N, N), dtype=int)
    sign = np.zeros((N, N))
    for i in range(N):
        for j in range(N):
            AB = mats[i] @ mats[j]
            comm[i, j] = np.allclose(AB, mats[j] @ mats[i])
            if comm[i, j]:
                # the product of two commuting Paulis is +/- a Pauli
                lab = tuple({(0, 0): 0, (1, 1): 0, (2, 2): 0, (3, 3): 0}.get((a, b), 6 - a - b if a and b else a + b) for a, b in zip(labels[i], labels[j]))
                k = labels.index(lab)
                s = np.trace(AB @ mats[k]).real / AB.shape[0]
                assert abs(abs(s) - 1) < 1e-9
                prod[i, j], sign[i, j] = k, s
    return labels, mats, comm, prod, sign


def stabilizer_states(n, mats, comm):
    """Density matrices of all pure n-qubit stabilizer states (n <= 2)."""
    d = 2 ** n
    out = []
    idx = range(1, len(mats))
    gens = [(i,) for i in idx] if n == 1 else [(i, j) for i in idx for j in idx if i < j and comm[i, j]]
    for g in gens:
        for signs in itertools.product((1, -1), repeat=n):
            P = np.eye(d, dtype=complex)
            for s, i in zip(signs, g):
                P = P @ (np.eye(d) + s * mats[i]) / 2
            if abs(np.trace(P).real - 1) < 1e-9 and not any(np.allclose(P, Q) for Q in out):
                out.append(P)
    return out


def min_pauli_lg(expect, comm, prod, sign):
    """Minimum of the four Leggett-Garg expressions over all triples of non-identity Pauli observables.
    expect[k] = <P_k>.  Sequential correlator: <P_i P_j> if they commute, 0 otherwise."""
    N = len(expect)
    C = np.where(comm, sign * expect[prod], 0.0)
    C = C[1:, 1:]
    best = np.inf
    for s12 in (1, -1):
        for s23 in (1, -1):
            L = 1 + s12 * C[:, :, None] + s23 * C[None, :, :] + s12 * s23 * C[:, None, :]
            best = min(best, L.min())
    return best


def t_stabilizer():
    labels, mats, comm, prod, sign = pauli_table(2)
    stabs = stabilizer_states(2, mats, comm)
    worst = min(min_pauli_lg(np.array([np.trace(rho @ M).real for M in mats]), comm, prod, sign) for rho in stabs)
    check("K38  two qubits: %d stabilizer states x all Pauli triples, minimum Leggett-Garg expression = %.2e (never negative)" % (len(stabs), worst),
          len(stabs) == 60 and worst > -TOL)
    # a magic state violates: system qubit with <X> = <Z> = 1/sqrt2, ancilla |0>
    r = np.array([1, 0, 1]) / np.sqrt(2)
    rho = np.kron((I2 + spin(r)) / 2, np.diag([1.0, 0]))
    v = min_pauli_lg(np.array([np.trace(rho @ M).real for M in mats]), comm, prod, sign)
    check("K39  magic state (Bloch vector (1,0,1)/sqrt2) with a |0> ancilla: minimum Leggett-Garg expression 1 - sqrt2", abs(v - (1 - np.sqrt(2))) < 1e-9, "%.4f" % v)
    P1, P2, P3 = np.kron(SZ, I2), np.kron(I2, SZ), np.kron(SX, I2)
    val = 1 - seq_corr(rho, P1, P2) - seq_corr(rho, P2, P3) + seq_corr(rho, P1, P3)
    check("K39  explicit triple Z1, Z2, X1 with Lueders updates gives the same value", abs(val - (1 - np.sqrt(2))) < 1e-9, "%.4f" % val)
    # a magic state that violates none: Bloch vector (0.4, 0.4, 0.4), any stabilizer ancilla qubit
    s1_labels, s1_mats, s1_comm, _, _ = pauli_table(1)
    anc = stabilizer_states(1, s1_mats, s1_comm)
    sys_rho = (I2 + spin(np.array([0.4, 0.4, 0.4]))) / 2
    worst = min(min_pauli_lg(np.array([np.trace(np.kron(sys_rho, a) @ M).real for M in mats]), comm, prod, sign) for a in anc)
    check("K39-not  magic state with Bloch vector (0.4,0.4,0.4), one stabilizer ancilla qubit: no Pauli triple violates (minimum %.3f)" % worst,
          len(anc) == 6 and worst > -TOL)
    # single-qubit formula: violation iff |r_i| + |r_j| > 1 for some pair
    ok = True
    for _ in range(40):
        rv = rng.normal(size=3); rv *= rng.uniform(0, 1) / np.linalg.norm(rv)
        rho = np.kron((I2 + spin(rv)) / 2, np.diag([1.0, 0]))
        v = min_pauli_lg(np.array([np.trace(rho @ M).real for M in mats]), comm, prod, sign)
        a = sorted(abs(rv))
        ok &= abs(min(v, 0) - min(1 - a[1] - a[2], 0)) < 1e-9
    check("K39  one system qubit: the minimum is min(0, 1 - |r_i| - |r_j|) over the two largest Bloch components", ok)
    # signalling in time inside the stabilizer fragment: |+>, Z then X
    plus = np.array([1, 1]) / np.sqrt(2)
    rho = np.outer(plus, plus)
    Pz, Px = proj_pm(SZ), proj_pm(SX)
    delta = np.trace(Px[1] @ rho).real - sum(np.trace(Px[1] @ Pz[a] @ rho @ Pz[a]).real for a in (1, -1))
    check("K37  stabilizer state |+>, Pauli Z then Pauli X: signalling in time, delta = 1/2", abs(delta - 0.5) < TOL)
    # clumsiness inside the stabilizer fragment: a constant 'observable' implemented by an unread measurement in another basis
    e00 = np.zeros(4); e00[0] = 1
    rho = np.outer(e00, e00).astype(complex)
    Zb = [np.diag((np.arange(4) == k).astype(float)).astype(complex) for k in range(4)]          # Z x Z basis
    Hd = np.kron(np.array([[1, 1], [1, -1]]), np.array([[1, 1], [1, -1]])) / 2
    Xb = [Hd @ P @ Hd for P in Zb]                                                               # X x X basis
    q3 = np.array([-1, 1, 1, 1])                                                                  # Q3 = 1 - 2|00><00|, read in the Z x Z basis
    c12 = -1.0                                                                                    # Q1 = +1 (unread Z x Z measurement), Q2 = -1 (unread X x X measurement)
    c13 = sum(q3[l] * np.trace(Zb[l] @ Zb[k] @ rho @ Zb[k]).real for k in range(4) for l in range(4))
    c23 = -sum(q3[l] * np.trace(Zb[l] @ Xb[k] @ rho @ Xb[k]).real for k in range(4) for l in range(4))
    check("PS39  clumsiness: trivial observables measured invasively give the Leggett-Garg expression -3/2 on |00>", abs(1 + c12 + c23 + c13 + 1.5) < TOL, "%.2f" % (1 + c12 + c23 + c13))


# ----------------------------------------------------------------------------- 8. Accardi-Fedullo and Leggett-Garg
def t_accardi():
    ok1 = ok2 = True
    for _ in range(2000):
        p, q, r = rng.uniform(0, 1, size=3)
        x, y, z = 2 * p - 1, 2 * q - 1, 2 * r - 1
        kolm = abs(p + q - 1) <= r <= 1 - abs(p - q)
        ok1 &= kolm == (min(lg_values(x, y, z)) >= 0)
        lhs = (p + q + r - 1) ** 2 - 4 * p * q * r
        det = 1 + 2 * x * y * z - x * x - y * y - z * z
        ok2 &= abs(lhs + det / 4) < 1e-12
    check("PS26  Accardi-Fedullo condition |p+q-1| <= r <= 1-|p-q|  <=>  the four Leggett-Garg inequalities with C = 2p - 1", ok1)
    check("PS38  (p+q+r-1)^2 - 4pqr = -det(Gram)/4: complex model <=> det >= 0, real model <=> det = 0", ok2)
    ns = [v / np.linalg.norm(v) for v in rng.normal(size=(3, 3))]
    Q = [spin(n) for n in ns]
    err = 0
    for i, j in ((0, 1), (1, 2), (0, 2)):
        vi = np.linalg.eigh(Q[i])[1][:, 1]
        vj = np.linalg.eigh(Q[j])[1][:, 1]
        p = abs(np.vdot(vi, vj)) ** 2
        err = max(err, abs(2 * p - 1 - ns[i] @ ns[j]), abs(seq_corr(rand_state(2), Q[i], Q[j]) - ns[i] @ ns[j]))
    check("PS26  qubit: 2 x transition probability - 1 = n_i . n_j = sequential correlator, for every state", err < 1e-9)


# ----------------------------------------------------------------------------- 9. two-point measurement scheme
def t_tpm():
    d = 3
    E = np.array([0.0, 1.0, 2.5])
    PE = [np.diag((np.arange(d) == k).astype(float)).astype(complex) for k in range(d)]
    U = rand_unitary(d)
    final = [U.conj().T @ P @ U for P in PE]                 # second energy measurement, Heisenberg picture
    tts = np.diag(rng.dirichlet(np.ones(d))).astype(complex)
    coh = rand_state(d)
    def defect(rho):
        return max(abs(np.trace(F @ (rho - dephase(rho, PE))).real) for F in final)
    check("K33  two-point scheme on a state commuting with H: no signalling in time", defect(tts) < TOL)
    check("K32  two-point scheme on an energy-coherent state: signalling in time for a generic drive", defect(coh) > 1e-4, "defect %.3f" % defect(coh))
    # T8: a registered sharp measurement of a non-commuting observable turns a Gibbs state into an energy-coherent state
    H = np.diag(E).astype(complex)
    gibbs = np.diag(np.exp(-E) / np.exp(-E).sum()).astype(complex)
    v = rand_unitary(d)[:, 0]
    P = np.outer(v, v.conj())
    post = P @ gibbs @ P / np.trace(P @ gibbs).real
    check("T8  Gibbs state, registered outcome of a sharp measurement that does not commute with H: the state acquires energy coherence",
          np.linalg.norm(post @ H - H @ post) > 1e-3 and np.linalg.norm(gibbs @ H - H @ gibbs) < TOL)


# ----------------------------------------------------------------------------- 10. Lueders rule as conditioning
def t_luders():
    d = 4
    W = rand_state(d)
    U = rand_unitary(d)
    P = sum(np.outer(U[:, k], U[:, k].conj()) for k in range(3))        # rank-3 projection
    Wp = P @ W @ P / np.trace(W @ P).real
    worst = 0
    for _ in range(20):
        V = rand_unitary(3)
        v = U[:, :3] @ V[:, 0]                                             # a ray inside the range of P
        Q = np.outer(v, v.conj())
        worst = max(worst, abs(np.trace(Wp @ Q).real - np.trace(W @ Q).real / np.trace(W @ P).real))
    # another update supported in P (dephase inside P) fails the condition on some sub-projection
    alt = sum(np.outer(U[:, k], U[:, k].conj()) @ W @ np.outer(U[:, k], U[:, k].conj()) for k in range(3)) / np.trace(W @ P).real
    v = U[:, :3] @ rand_unitary(3)[:, 0]
    Q = np.outer(v, v.conj())
    gap = abs(np.trace(alt @ Q).real - np.trace(W @ Q).real / np.trace(W @ P).real)
    check("L8  Lueders state PWP/Tr(WP) rescales the probability of every projection below P; a dephased alternative does not", worst < TOL and gap > 1e-4,
          "max error %.1e, alternative off by %.3f" % (worst, gap))


# ----------------------------------------------------------------------------- 11. Gaussian fragment
def t_gauss():
    # wave function on a grid; a position measurement of resolution s that is not read out multiplies
    # <q|rho|q'> by exp(-(q-q')^2 / (8 s^2)); the momentum distribution is then broadened by 1/(4 s^2)
    n, Lbox = 512, 40.0
    q = (np.arange(n) - n // 2) * (Lbox / n)
    psi = np.exp(-q ** 2 / 2) * np.exp(0.3j * q)
    psi /= np.linalg.norm(psi)
    rho = np.outer(psi, psi.conj())
    s = 0.7
    after = rho * np.exp(-(q[:, None] - q[None, :]) ** 2 / (8 * s * s))
    F = np.fft.fftshift(np.fft.fft(np.eye(n), norm="ortho"), axes=0)
    p = np.fft.fftshift(np.fft.fftfreq(n, d=Lbox / n)) * 2 * np.pi
    def pvar(r):
        w = np.real(np.einsum("ki,ij,kj->k", F, r, F.conj()))
        m = (w * p).sum()
        return (w * p * p).sum() - m * m
    v0, v1 = pvar(rho), pvar(after)
    check("K36  Gaussian state, unread Gaussian position measurement of resolution s: momentum variance grows by 1/(4 s^2)",
          abs((v1 - v0) - 1 / (4 * s * s)) < 1e-3, "%.4f -> %.4f, expected increase %.4f" % (v0, v1, 1 / (4 * s * s)))


if __name__ == "__main__":
    for t in (t_ltp, t_interference, t_lg, t_nsit3, t_disturbance, t_toy, t_stabilizer, t_accardi, t_tpm, t_luders, t_gauss):
        t()
    bad = [r for r in RESULTS if not r[1]]
    print("\n%d checks, %d failed" % (len(RESULTS), len(bad)))
    sys.exit(1 if bad else 0)
