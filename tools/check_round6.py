#!/usr/bin/env python3
"""check_round6.py - numerical checks of the statements of round 6 (version 3.2) that carry a proof.

Each check evaluates one record on an explicit or random instance.  Needs numpy only.
Run from the repository root:  python3 tools/check_round6.py
"""
import itertools, math, sys
import numpy as np

rng = np.random.default_rng(20261130)
TOL = 1e-9
RESULTS = []


def check(name, ok, detail=""):
    RESULTS.append((name, bool(ok)))
    print(("PASS  " if ok else "FAIL  ") + name + (("   [" + detail + "]") if detail else ""))


def rand_state(d):
    a = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))
    r = a @ a.conj().T
    return r / np.trace(r).real


def rand_unitary(d):
    q, r = np.linalg.qr(rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d)))
    return q * (np.diag(r) / abs(np.diag(r)))


def entropy(p):
    p = np.asarray(p, float); p = p[p > 1e-15]
    return float(-(p * np.log2(p)).sum())


def vn(rho):
    return entropy(np.linalg.eigvalsh(rho))


I2 = np.eye(2); X = np.array([[0, 1], [1, 0]], complex); Y = np.array([[0, -1j], [1j, 0]]); Z = np.diag([1.0, -1]).astype(complex)
kron = lambda *a: __import__("functools").reduce(np.kron, a)


# ----------------------------------------------------------------------------- uncertainty
def t_uncert():
    worst = 9.0
    for d in (2, 3, 4):
        U, V = rand_unitary(d), rand_unitary(d)
        c = abs(U.conj().T @ V).max()
        for _ in range(60):
            rho = rand_state(d)
            hA = entropy([np.vdot(U[:, k], rho @ U[:, k]).real for k in range(d)])
            hB = entropy([np.vdot(V[:, k], rho @ V[:, k]).real for k in range(d)])
            worst = min(worst, hA + hB + 2 * np.log2(c))
    check("AU1/K43  Maassen-Uffink: H(A) + H(B) >= -2 log c on random bases and states", worst > -1e-9, "smallest margin %.3f" % worst)
    A = np.diag([1.0, 2, 3]).astype(complex)
    B = np.zeros((3, 3), complex); B[0, 0] = 1; B[1:, 1:] = np.eye(2) + X
    e0 = np.array([1, 0, 0], complex)
    comm = np.linalg.norm(A @ B - B @ A)
    sharp = abs(np.vdot(e0, A @ A @ e0) - np.vdot(e0, A @ e0) ** 2) + abs(np.vdot(e0, B @ B @ e0) - np.vdot(e0, B @ e0) ** 2)
    check("AU2  d = 3: A and B do not commute and share an eigenvector with zero variance in both", comm > 0.5 and sharp < TOL, "||[A,B]|| = %.2f" % comm)


# ----------------------------------------------------------------------------- GHZ, Peres-Mermin, CHSH with real numbers
def t_logic():
    ghz = np.zeros(8, complex); ghz[0] = ghz[7] = 1 / np.sqrt(2)
    ev = lambda O: np.vdot(ghz, O @ ghz).real
    vals = [ev(kron(X, Y, Y)), ev(kron(Y, X, Y)), ev(kron(Y, Y, X)), ev(kron(X, X, X))]
    check("AU12  GHZ state: <XYY> = <YXY> = <YYX> = -1 and <XXX> = +1 (local values give the product of the four as +1, here it is -1)",
          np.allclose(vals, [-1, -1, -1, 1]), str(np.round(vals, 6)))
    sq = [[kron(X, I2), kron(I2, X), kron(X, X)], [kron(I2, Z), kron(Z, I2), kron(Z, Z)], [kron(X, Z), kron(Z, X), kron(Y, Y)]]
    rows = [np.allclose(r[0] @ r[1] @ r[2], np.eye(4)) for r in sq]
    cols = [sq[0][j] @ sq[1][j] @ sq[2][j] for j in range(3)]
    okc = np.allclose(cols[0], np.eye(4)) and np.allclose(cols[1], np.eye(4)) and np.allclose(cols[2], -np.eye(4))
    comm = all(np.allclose(a @ b, b @ a) for r in sq for a in r for b in r) and all(np.allclose(sq[i][j] @ sq[k][j], sq[k][j] @ sq[i][j]) for j in range(3) for i in range(3) for k in range(3))
    check("AU13  Peres-Mermin square of two-qubit Paulis: rows multiply to +1, columns to +1, +1, -1; each row and column commutes", all(rows) and okc and comm)
    phi = np.array([1, 0, 0, 1]) / np.sqrt(2)
    a0, a1 = Z, X
    b0, b1 = (Z + X) / np.sqrt(2), (Z - X) / np.sqrt(2)
    chsh = sum(s * np.vdot(phi, kron(a, b) @ phi).real for s, a, b in ((1, a0, b0), (1, a0, b1), (1, a1, b0), (-1, a1, b1)))
    real = all(np.allclose(m.imag, 0) for m in (a0, a1, b0, b1))
    check("AU41  CHSH = 2 sqrt 2 with a real state and real observables", real and abs(chsh - 2 * np.sqrt(2)) < TOL, "%.6f" % chsh)


# ----------------------------------------------------------------------------- three-box paradox
def t_pps():
    pre = np.ones(3) / np.sqrt(3)
    post = np.array([1, 1, -1]) / np.sqrt(3)
    P = [np.diag((np.arange(3) == k).astype(float)) for k in range(3)]
    def abl(k):
        num = abs(post @ P[k] @ pre) ** 2
        return num / (num + abs(post @ (np.eye(3) - P[k]) @ pre) ** 2)
    wv = [(post @ P[k] @ pre) / (post @ pre) for k in range(3)]
    check("AU21  three-box paradox: ABL probabilities 1 for box A and for box B; weak values 1, 1, -1",
          abs(abl(0) - 1) < TOL and abs(abl(1) - 1) < TOL and np.allclose(wv, [1, 1, -1]), "weak values %s" % np.round(np.real(wv), 6))
    rho = np.outer(pre, pre)
    p0 = abs(post @ pre) ** 2
    coarse = [sum(abs(post @ Q @ pre) ** 2 for Q in (P[k], np.eye(3) - P[k])) for k in (0, 1)]
    fine = sum(abs(post @ Q @ pre) ** 2 for Q in P)
    check("AU20  three-box: the coarse intermediate measurements do not change the post-selection probability (1/9); the fine one does (1/3)",
          abs(p0 - 1 / 9) < TOL and np.allclose(coarse, 1 / 9) and abs(fine - 1 / 3) < TOL)


# ----------------------------------------------------------------------------- quantum optics in a truncated Fock space
def fock_ops(n):
    a = np.diag(np.sqrt(np.arange(1, n)), 1).astype(complex)
    return a, a.conj().T @ a


def expm_h(H, t=1.0):
    w, v = np.linalg.eigh(H)
    return (v * np.exp(-1j * t * w)) @ v.conj().T


def coherent(alpha, n):
    v = np.array([alpha ** k / math.sqrt(math.factorial(k)) for k in range(n)], complex)
    return v * np.exp(-abs(alpha) ** 2 / 2)


def t_optics():
    n = 60
    a, num = fock_ops(n)
    def stats(psi):
        m = np.vdot(psi, num @ psi).real
        v = np.vdot(psi, num @ num @ psi).real - m * m
        g2 = np.vdot(psi, a.conj().T @ a.conj().T @ a @ a @ psi).real / m ** 2
        return (v - m) / m, g2
    one = np.zeros(n, complex); one[1] = 1
    q1, g1 = stats(one)
    qc, gc = stats(coherent(1.3, n))
    r = 0.5
    S = expm_h(1j * r / 2 * (a @ a - a.conj().T @ a.conj().T))
    sq = S[:, 0]
    qs, gs = stats(sq)
    xq = (a + a.conj().T) / np.sqrt(2)
    pq = (a - a.conj().T) / (1j * np.sqrt(2))
    varx = np.vdot(sq, xq @ xq @ sq).real - np.vdot(sq, xq @ sq).real ** 2
    varp = np.vdot(sq, pq @ pq @ sq).real - np.vdot(sq, pq @ sq).real ** 2
    check("K41  single photon: Mandel Q = -1 and g2(0) = 0; coherent state: Q = 0, g2 = 1", abs(q1 + 1) < TOL and abs(g1) < TOL and abs(qc) < 1e-6 and abs(gc - 1) < 1e-6)
    check("AU26/AU29  squeezed vacuum: one quadrature variance below the vacuum value 1/2 (P-nonclassical), yet Q > 0 and g2 > 1",
          min(varx, varp) < 0.5 - 1e-3 and qs > 0.1 and gs > 1.1, "variances %.3f, %.3f; Q = %.2f; g2 = %.2f" % (varx, varp, qs, gs))
    # beam splitter on two modes
    m = 9
    a1, _ = fock_ops(m)
    A, B = np.kron(a1, np.eye(m)), np.kron(np.eye(m), a1)
    BS = expm_h((np.pi / 4) * (A.conj().T @ B + B.conj().T @ A))            # balanced beam splitter
    def reduced_purity(psi):
        M = psi.reshape(m, m)
        rA = M @ M.conj().T
        return np.trace(rA @ rA).real
    e = lambda i, j: np.eye(m * m)[i * m + j].astype(complex)
    out10 = BS @ e(1, 0)
    check("T9/T12  one photon (a Fock state) and vacuum on a balanced beam splitter: the two output modes are entangled (purity of one mode 1/2)", abs(reduced_purity(out10) - 0.5) < 1e-9)
    coh = np.kron(coherent(0.6, m), coherent(0.0, m)); coh /= np.linalg.norm(coh)
    outc = BS @ coh
    check("T10  coherent state and vacuum on a beam splitter: the output is a product state (purity of one mode 1)", abs(reduced_purity(outc) - 1) < 1e-6, "%.8f" % reduced_purity(outc))
    out11 = BS @ e(1, 1)
    p11 = abs(out11[1 * m + 1]) ** 2
    hom_state = abs(abs(out11[2 * m + 0]) ** 2 - 0.5) < 1e-9 and abs(abs(out11[0 * m + 2]) ** 2 - 0.5) < 1e-9
    check("AU31/AU30  two single photons on a balanced beam splitter: coincidence probability 0, output (|2,0> - |0,2>)/sqrt 2 up to phases", p11 < 1e-12 and hom_state)
    # classical fields: coincidence rate ~ I1 I2 averaged over the relative phase; distinguishable inputs do not interfere
    vis = []
    for ratio in (1.0, 0.5, 2.0, 0.1):
        ia, ib = 1.0, ratio
        phis = np.linspace(0, 2 * np.pi, 20000, endpoint=False)
        i1 = (ia + ib + 2 * np.sqrt(ia * ib) * np.cos(phis)) / 2
        i2 = (ia + ib - 2 * np.sqrt(ia * ib) * np.cos(phis)) / 2
        c_int = np.mean(i1 * i2)
        c_dist = ((ia + ib) / 2) ** 2
        vis.append((c_dist - c_int) / c_dist)
    check("AU30  classical fields with a random relative phase: the dip of the coincidence rate is at most 1/2, reached for equal intensities",
          max(vis) < 0.5 + 1e-6 and abs(vis[0] - 0.5) < 1e-6, "visibilities %s" % np.round(vis, 3))


# ----------------------------------------------------------------------------- Zeno
def t_zeno():
    theta = np.pi / 2                       # without measurements the state is fully rotated away
    surv = [np.cos(theta / N) ** (2 * N) for N in (1, 4, 16, 64, 256)]
    check("L19  two-level system, N sharp measurements during a rotation by pi/2: survival probability cos^(2N)(pi/2N) -> 1",
          surv[0] < 1e-12 and all(b > a for a, b in zip(surv, surv[1:])) and surv[-1] > 0.99, " ".join("%.3f" % v for v in surv))
    N = 8
    U = expm_h(X / 2 * (theta * 2 / N))     # rotation by theta/N about x, in Bloch angle 2 theta/N... kept explicit below
    P0, P1 = np.diag([1.0, 0]).astype(complex), np.diag([0, 1.0]).astype(complex)
    rho = P0.copy(); rho_m = P0.copy()
    for _ in range(N):
        rho = U @ rho @ U.conj().T
        rho_m = U @ rho_m @ U.conj().T
        rho_m = P0 @ rho_m @ P0 + P1 @ rho_m @ P1          # measurement, outcome not used
    check("AU42  the same sequence with and without the unread measurements gives different final statistics (signalling in time)",
          abs(rho[0, 0].real - rho_m[0, 0].real) > 0.05, "p(0): %.3f without, %.3f with" % (rho[0, 0].real, rho_m[0, 0].real))


# ----------------------------------------------------------------------------- geometric phase and Kirkwood-Dirac
def t_geom():
    worst = 0
    for _ in range(200):
        ns = [v / np.linalg.norm(v) for v in rng.normal(size=(3, 3))]
        kets = [np.linalg.eigh(n[0] * X + n[1] * Y + n[2] * Z)[1][:, 1] for n in ns]
        psi, av, bv = kets
        kd = np.vdot(bv, av) * np.vdot(av, psi) * np.vdot(psi, bv)                        # Q(a, b) for the pure state psi
        barg = np.trace(np.outer(psi, psi.conj()) @ np.outer(bv, bv.conj()) @ np.outer(av, av.conj()))
        worst = max(worst, abs(kd - barg))
        # solid angle of the geodesic triangle (n_psi, n_a, n_b)
        num = np.dot(ns[0], np.cross(ns[1], ns[2]))
        den = 1 + ns[0] @ ns[1] + ns[1] @ ns[2] + ns[0] @ ns[2]
        omega = 2 * np.arctan2(num, den)
        worst = max(worst, abs(abs(np.angle(kd)) - abs(omega) / 2))
    check("AU46  qubit: the Kirkwood-Dirac entry of a pure state is the three-vertex Bargmann invariant; |arg| = half the solid angle of the triangle", worst < 1e-8, "max error %.1e" % worst)
    worst = 0
    for _ in range(100):
        vs = [v / np.linalg.norm(v) for v in rng.normal(size=(3, 4))]                      # real vectors
        worst = max(worst, abs((vs[0] @ vs[1]) * (vs[1] @ vs[2]) * (vs[2] @ vs[0]) - np.real((vs[0] @ vs[1]) * (vs[1] @ vs[2]) * (vs[2] @ vs[0]))))
    check("AU47  real amplitudes: Bargmann invariants are real, so the phase is 0 or pi", worst < TOL)


# ----------------------------------------------------------------------------- histories
def t_histories():
    worst = 0
    for _ in range(40):
        d = 3
        rho = rand_state(d)
        bases = [rand_unitary(d) for _ in range(3)]
        proj = [[np.outer(U[:, k], U[:, k].conj()) for k in range(d)] for U in bases]
        C = {al: proj[2][al[2]] @ proj[1][al[1]] @ proj[0][al[0]] for al in itertools.product(range(d), repeat=3)}
        for al, Ca in C.items():
            lhs = np.trace(Ca @ rho)
            rhs = sum(np.trace(Ca @ rho @ Cb.conj().T) for Cb in C.values())
            worst = max(worst, abs(lhs - rhs))
    check("AU50  Tr(C_a rho) = sum_b Tr(C_a rho C_b^dagger): with vanishing real off-diagonal terms the real part of the sequence KD entry is the history probability", worst < 1e-9, "max error %.1e" % worst)
    # a consistent family that is not built from commuting projectors: maximally mixed qubit, two times, any two bases
    U, V = rand_unitary(2), rand_unitary(2)
    P = [np.outer(U[:, k], U[:, k].conj()) for k in range(2)]; Q = [np.outer(V[:, k], V[:, k].conj()) for k in range(2)]
    rho = I2 / 2
    C = {(a, b): Q[b] @ P[a] for a in range(2) for b in range(2)}
    off = max(abs(np.trace(C[x] @ rho @ C[y].conj().T).real) for x in C for y in C if x != y)
    kd = min(np.trace(C[x] @ rho).real for x in C)
    check("AU50  example: two-time histories of the maximally mixed qubit are consistent for any two bases, and the real part of the KD distribution is nonnegative",
          off < TOL and kd > -TOL)


# ----------------------------------------------------------------------------- thermodynamics
def t_thermo():
    d = 4
    beta = 0.7
    H0 = np.diag(np.sort(rng.uniform(0, 2, d))).astype(complex)
    V = rand_unitary(d); H1 = V @ np.diag(np.sort(rng.uniform(0, 3, d))) @ V.conj().T
    U = rand_unitary(d)
    e0 = np.diag(H0).real
    e1, v1 = np.linalg.eigh(H1)
    p0 = np.exp(-beta * e0); Z0 = p0.sum(); p0 /= Z0
    Z1 = np.exp(-beta * e1).sum()
    avg = sum(p0[i] * abs(np.vdot(v1[:, j], U[:, i])) ** 2 * np.exp(-beta * (e1[j] - e0[i])) for i in range(d) for j in range(d))
    check("L18  two-point measurement scheme on a Gibbs state: <exp(-beta W)> = Z1/Z0", abs(avg - Z1 / Z0) < 1e-9, "%.6f = %.6f" % (avg, Z1 / Z0))
    # Landauer, equality version of Reeb and Wolf
    ds, dr = 2, 4
    HR = np.diag(np.sort(rng.uniform(0, 2, dr))).astype(complex)
    gR = np.diag(np.exp(-beta * np.diag(HR).real)); gR = gR / np.trace(gR).real
    rhoS = rand_state(ds)
    W = rand_unitary(ds * dr)
    out = W @ np.kron(rhoS, gR) @ W.conj().T
    T = out.reshape(ds, dr, ds, dr)
    rS = np.einsum("ajbj->ab", T); rR = np.einsum("iaib->ab", T)
    LN2 = np.log(2)
    dS = (vn(rhoS) - vn(rS)) * LN2                                             # entropy decrease of the system, in nats
    Q = np.trace(HR @ (rR - gR)).real                                           # heat given to the reservoir
    mutual = (vn(rS) + vn(rR) - vn(out)) * LN2
    w, v = np.linalg.eigh(rR)
    rel = float(np.trace(rR @ ((v * np.log(np.clip(w, 1e-300, None))) @ v.conj().T - np.diag(np.log(np.diag(gR).real)))).real)
    check("L17  Landauer, equality version: beta Q = Delta S + I(S':R') + D(rho_R' || rho_R), hence beta Q >= Delta S",
          abs(beta * Q - (dS + mutual + rel)) < 1e-8 and beta * Q >= dS - 1e-9, "beta Q = %.4f, Delta S = %.4f" % (beta * Q, dS))
    bell = np.zeros(4); bell[0] = bell[3] = 1 / np.sqrt(2)
    rb = np.outer(bell, bell)
    cond_bell = vn(rb) - vn(np.einsum("iaib->ab", rb.reshape(2, 2, 2, 2)))
    worst = 9
    for _ in range(200):
        k = 4
        ps = rng.dirichlet(np.ones(k))
        rho = sum(p * np.kron(rand_state(2), rand_state(2)) for p in ps)
        worst = min(worst, vn(rho) - vn(np.einsum("iaib->ab", rho.reshape(2, 2, 2, 2))))
    check("Q13/Q14  conditional entropy H(S|M): -1 for a maximally entangled pair, nonnegative for separable states (200 random mixtures of products)",
          abs(cond_bell + 1) < 1e-9 and worst > -1e-9, "separable minimum %.3f" % worst)
    r = np.tanh(np.sqrt(3) * 1.0) * np.ones(3) / np.sqrt(3)
    Hq = -(X + Y + Z)
    w, v = np.linalg.eigh(Hq)
    g = (v * np.exp(-1.0 * w)) @ v.conj().T; g /= np.trace(g).real
    bl = np.array([np.trace(g @ P).real for P in (X, Y, Z)])
    check("AU60  qubit Gibbs state for H = -(X + Y + Z) at beta = 1: Bloch vector tanh(sqrt 3)(1,1,1)/sqrt 3, outside the stabilizer octahedron",
          np.allclose(bl, r) and abs(bl).sum() > 1 + 1e-3, "sum of |r_i| = %.3f" % abs(bl).sum())


# ----------------------------------------------------------------------------- sub-clusters of the state layer
def t_states():
    from numpy.polynomial.laguerre import lagval
    # graph states: pure, stabilized by K_a, every single-qubit marginal maximally mixed
    plus = np.array([1, 1]) / np.sqrt(2)
    def graph_state(n, edges):
        psi = kron(*([plus] * n)).astype(complex)
        idx = np.arange(2 ** n)
        for a, b in edges:
            bit = lambda q: (idx >> (n - 1 - q)) & 1
            psi = psi * np.where((bit(a) & bit(b)) == 1, -1, 1)
        return psi
    def op(n, a, P):
        return kron(*[P if q == a else I2 for q in range(n)])
    ok_stab, ok_mix = True, True
    for n, edges in ((2, [(0, 1)]), (3, [(0, 1), (1, 2)]), (4, [(0, 1), (1, 2), (2, 3), (3, 0)]), (4, [(0, 1), (0, 2), (0, 3)]), (5, [(0, 1), (1, 2), (2, 3), (3, 4)])):
        psi = graph_state(n, edges)
        for a in range(n):
            K = op(n, a, X)
            for x, y in edges:
                if a in (x, y):
                    K = K @ op(n, y if x == a else x, Z)
            ok_stab &= np.allclose(K @ psi, psi)
            ok_mix &= all(abs(np.vdot(psi, op(n, a, P) @ psi)) < 1e-12 for P in (X, Y, Z))
    check("AU67/AU68  graph states of five connected graphs: K_a|G> = |G> for every vertex, and every single-qubit marginal is maximally mixed (pure and entangled)", ok_stab and ok_mix)
    # light: truncated Fock space
    n = 70
    a, num = fock_ops(n)
    ad = a.conj().T
    D = lambda al: expm_h(1j * (al * ad - np.conj(al) * a))
    xq = (a + ad) / np.sqrt(2)
    parity = np.diag((-1.0) ** np.arange(n)).astype(complex)
    def var(rho, O):
        return (np.trace(rho @ O @ O) - np.trace(rho @ O) ** 2).real
    worst = 9.0
    for _ in range(40):                                   # random mixtures of coherent states, random quadrature
        k = int(rng.integers(1, 5))
        ps = rng.dirichlet(np.ones(k))
        als = (rng.normal(size=k) + 1j * rng.normal(size=k)) * 0.8
        rho = sum(p * np.outer(coherent(al, n), coherent(al, n).conj()) for p, al in zip(ps, als))
        th = rng.uniform(0, np.pi)
        xth = (a * np.exp(-1j * th) + ad * np.exp(1j * th)) / np.sqrt(2)
        worst = min(worst, var(rho, xth))
    r = 0.5
    S = expm_h(1j * r / 2 * (a @ a - ad @ ad))
    sq = S[:, 0]
    vsq = var(np.outer(sq, sq.conj()), xq)
    check("AU73  mixtures of coherent states: no quadrature variance below 1/2 (40 random mixtures); squeezed vacuum: exp(-2r)/2",
          worst > 0.5 - 1e-6 and abs(vsq - np.exp(-2 * r) / 2) < 1e-6, "smallest %.4f; squeezed %.4f" % (worst, vsq))
    okW, okQ, mins = True, True, []
    for m in (1, 2, 3, 4):
        fk = np.zeros(n, complex); fk[m] = 1
        vals = []
        for al in np.linspace(0, 1.6, 33):
            v = D(al) @ parity @ D(al).conj().T
            w = np.vdot(fk, v @ fk).real / np.pi
            r2 = 2 * al ** 2                                # r^2 = x^2 + p^2 = 2 |alpha|^2
            okW &= abs(w - ((-1) ** m / np.pi) * np.exp(-r2) * lagval(2 * r2, [0] * m + [1])) < 1e-7
            vals.append(w)
        mins.append(min(vals))
        mean = np.vdot(fk, num @ fk).real
        q = (np.vdot(fk, num @ num @ fk).real - mean ** 2 - mean) / mean
        g2 = np.vdot(fk, ad @ ad @ a @ a @ fk).real / mean ** 2
        okQ &= abs(q + 1) < 1e-9 and abs(g2 - (1 - 1 / m)) < 1e-9
    check("AU74  Fock states n = 1..4: the displaced-parity value equals ((-1)^n/pi) exp(-r^2) L_n(2 r^2) and is negative somewhere",
          okW and all(v < -1e-3 for v in mins), "minima " + " ".join("%.3f" % v for v in mins))
    check("K49  Fock states n = 1..4: Q = -1 and g2(0) = 1 - 1/n", okQ)
    n2 = 150
    a2, num2 = fock_ops(n2)
    ad2 = a2.conj().T
    S2 = expm_h(1j * r / 2 * (a2 @ a2 - ad2 @ ad2))
    def qpar(psi):
        mean = np.vdot(psi, num2 @ psi).real
        return (np.vdot(psi, num2 @ num2 @ psi).real - mean ** 2 - mean) / mean, mean
    al = 3.0
    amp = expm_h(1j * al * (ad2 - a2)) @ S2[:, 0]
    q_amp, mean_amp = qpar(amp)
    q_formula = (al ** 2 * np.exp(-2 * r) + 2 * np.sinh(r) ** 2 * np.cosh(r) ** 2 - (al ** 2 + np.sinh(r) ** 2)) / (al ** 2 + np.sinh(r) ** 2)
    check("K50  displaced squeezed state (alpha = 3, r = 0.5, amplitude quadrature squeezed): Q < 0, equal to the closed form",
          q_amp < -0.5 and abs(q_amp - q_formula) < 1e-6 and abs(mean_amp - (al ** 2 + np.sinh(r) ** 2)) < 1e-6, "Q = %.4f" % q_amp)
    q_vac, _ = qpar(S2[:, 0])
    check("K50-not  squeezed vacuum: Q = cosh 2r > 0", abs(q_vac - np.cosh(2 * r)) < 1e-6, "Q = %.4f" % q_vac)
    m = 26
    a1, _ = fock_ops(m)
    A, B = np.kron(a1, np.eye(m)), np.kron(np.eye(m), a1)
    BS = expm_h((np.pi / 4) * (A.conj().T @ B + B.conj().T @ A))
    r3 = 0.4
    S1 = expm_h(1j * r3 / 2 * (a1 @ a1 - a1.conj().T @ a1.conj().T))
    vac = np.zeros(m, complex); vac[0] = 1
    out = (BS @ np.kron(S1[:, 0], vac)).reshape(m, m)
    rA = out @ out.conj().T
    pur = np.trace(rA @ rA).real
    check("T13  squeezed vacuum and vacuum on a balanced beam splitter: pure output with a mixed single-mode marginal (entangled)", pur < 0.99 and abs(np.trace(rA).real - 1) < 1e-6, "purity of one mode %.4f" % pur)


if __name__ == "__main__":
    for t in (t_uncert, t_logic, t_pps, t_optics, t_zeno, t_geom, t_histories, t_thermo, t_states):
        t()
    bad = [r for r in RESULTS if not r[1]]
    print("\n%d checks, %d failed" % (len(RESULTS), len(bad)))
    sys.exit(1 if bad else 0)
