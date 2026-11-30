#!/usr/bin/env python3
"""families.py - order structure inside one layer of an epistemic graph (reference implementation).

A layer (state clusters, effects, witnesses, ...) carries three kinds of recorded relations between
two of its own nodes:

  inclusion   a <= b   "a is a special case of b": every instance of a is an instance of b
                       (set inclusion for clusters, entailment for effects and axioms,
                        'fires wherever' for witnesses, sub-theory for models);
  exclusion   a _|_ b  the two share no instance;
  separation  a !<= b  a recorded counterexample to a <= b.

From these the module computes, without any physics:

  * the closure of the inclusions (what follows by composition), with the conditions each
    derivation uses, and the equivalence classes;
  * the covering relation (Hasse diagram) and a tree for drawing: each node under its most
    specific generalisation, with the other generalisations listed;
  * derived exclusions (a <= a', a' _|_ b', b <= b'  =>  a _|_ b);
  * clashes between a derived inclusion and a recorded exclusion or separation;
  * for an incidence table objects x attributes with entries has / lacks (models x effects, or
    table columns x clusters): its closure under the two orders, the inclusions that an object
    refutes, and the unrefuted, unrecorded inclusions that at least two objects support
    (single-premise attribute exploration; Ganter and Wille, Formal Concept Analysis, 1999).

Conditions.  An inclusion may hold only under a condition.  No derivation uses more than one
condition in words.  Scope tokens (the tokens of
hyperclosure.Scopes) are checked for compatibility; any other condition is carried as the token
"cond:<arc id>" and is never assumed to hold.  A cluster may carry an intrinsic scope: a scope that
is part of its definition (coherent states of light live in continuous variables).  'Unconditional'
means: derived with no token beyond the intrinsic scope of the smaller node.

Drawing.  The nested frames show one generalisation per node.  A node is put under a conditional
generalisation only if every node already inside it is, under compatible conditions, a special case
of that generalisation too; otherwise the nesting would display an inclusion that does not hold.
"""
from collections import defaultdict
import hyperclosure as hc


def _arc_tokens(a):
    return list(a.get("scope", ())) + (["cond:" + a["id"]] if a.get("cond") else [])


def _n_cond(tokens):
    """Number of conditions in words.  Two of them refer to two setups; their conjunction is not checked, so no derivation uses two."""
    return sum(1 for t in tokens if t.startswith("cond:"))


def order_structure(nodes, arcs, excl=(), seps=(), scopes=None, rep=(), intrinsic=None):
    """nodes: ids in display order.  arcs: [{id, sub, sup, scope, cond}].  excl: [{id, a, b, scope}].
    seps: [{id, sub, sup}].  rep: preferred representatives (drawn above their equivalents).
    intrinsic: {node: scope tokens that belong to its definition}."""
    scopes = scopes or hc.Scopes()
    own = {n: frozenset(scopes.close(set((intrinsic or {}).get(n, ())))) for n in nodes}
    rel = lambda a, sc: frozenset(sc) - own[a]            # the conditions of a derivation that the definition of a does not supply
    idx = {n: i for i, n in enumerate(nodes)}
    prio = {n: ((0, list(rep).index(n)) if n in rep else (1, idx[n])) for n in nodes}
    arcs = [a for a in arcs if a["sub"] in idx and a["sup"] in idx]
    incl = hc.inclusion_paths(nodes, [dict(a, scope=_arc_tokens(a)) for a in arcs], scopes, maxlen=8)
    incl = {k: [d for d in v if _n_cond(d[1]) <= 1] for k, v in incl.items()}       # at most one condition in words per derivation
    incl = {k: v for k, v in incl.items() if v}
    ders = lambda a, b: incl.get((a, b), []) if a != b else []
    leq_u = lambda a, b: a == b or any(not rel(a, sc) for _, sc in ders(a, b))
    leq_c = lambda a, b: a == b or bool(ders(a, b))
    best = lambda a, b: min(ders(a, b), key=lambda d: (len(rel(a, d[1])), len(d[0]), d[0]))

    # ---- equivalence classes of the unconditional order
    cls = {}
    for n in nodes:
        mates = [m for m in nodes if leq_u(n, m) and leq_u(m, n)]
        cls[n] = min(mates, key=lambda m: prio[m])
    reps = [n for n in nodes if cls[n] == n]
    lt_u = lambda a, b: leq_u(a, b) and not leq_u(b, a)
    down = {r: [n for n in nodes if leq_u(n, r)] for r in reps}

    # ---- covering relation
    hasse = []
    for a in reps:
        ups = [b for b in reps if lt_u(a, b)]
        for b in ups:
            if not any(lt_u(c, b) for c in ups if c != b):
                hasse.append((a, b))

    # ---- one parent per class, for drawing
    parent, link = {}, {}
    for a in reps:
        cands = [b for (x, b) in hasse if x == a]
        if cands:
            b = min(cands, key=lambda b: (len(down[b]), prio[b]))
            via, sc = min((d for d in ders(a, b) if not rel(a, d[1])), key=lambda d: (len(d[0]), d[0]))
            parent[a], link[a] = b, {"via": list(via), "cond": []}
            continue
        cc = [b for b in reps if b != a and leq_c(a, b) and not leq_u(a, b) and (not leq_c(b, a) or prio[b] < prio[a])
              and all(leq_c(x, b) for x in down[a])]
        cc = [b for b in cc if not any(c != b and leq_c(c, b) and not leq_c(b, c) for c in cc)]
        if cc:
            b = min(cc, key=lambda b: (len(rel(a, best(a, b)[1])), len(best(a, b)[0]), len(down[b]), prio[b]))
            via, sc = best(a, b)
            parent[a], link[a] = b, {"via": list(via), "cond": sorted(rel(a, sc))}
    for a in reps:                                   # no cycles through conditional links
        seen, x = [a], a
        while x in parent:
            x = parent[x]
            if x in seen:
                worst = max(seen[seen.index(x):], key=lambda n: (bool(link[n]["cond"]), prio[n]))
                del parent[worst], link[worst]
                break
            seen.append(x)

    kids = defaultdict(list)
    for a, b in parent.items():
        kids[b].append(a)
    order, info, frames = [], {}, []

    def walk(r, depth):
        members = sorted((n for n in nodes if cls[n] == r), key=lambda n: prio[n])
        start = len(order)
        for m in members:
            order.append(m)
            info[m] = {"depth": depth, "parent": parent.get(r), "via": link.get(r, {}).get("via", []), "cond": link.get(r, {}).get("cond", []),
                       "equiv": [x for x in members if x != m], "gap": False, "also": []}
        for k in sorted(kids[r], key=lambda n: (bool(link[n]["cond"]), idx[n])):
            walk(k, depth + 1)
        if len(order) - start > 1:
            frames.append({"top": r, "members": order[start:], "level": depth, "cond": bool(link.get(r, {}).get("cond"))})

    roots = [r for r in reps if r not in parent]
    prev_family = False
    for r in roots:
        n0 = len(order)
        walk(r, 0)
        fam = len(order) - n0 > 1
        info[r]["gap"] = n0 > 0 and (fam or prev_family)
        prev_family = fam
    frames.sort(key=lambda f: (order.index(f["top"]), f["level"]))

    # ---- other generalisations of a node (not on its path to the root)
    for n in nodes:
        anc, x = set(), cls[n]
        while x in parent:
            x = parent[x]
            anc.add(x)
        for b in reps:
            if b == cls[n] or b in anc or not leq_c(n, b) or (leq_c(b, n) and prio[b] > prio[cls[n]]):
                continue
            if any(leq_c(b, x) and leq_c(x, b) for x in anc):
                continue                                         # conditionally equivalent to a node the tree already puts above n
            if any(c not in (b, cls[n]) and leq_c(n, c) and leq_c(c, b) and not leq_c(b, c) for c in reps):
                continue                                         # reached through a nearer generalisation
            via, sc = best(n, b)
            info[n]["also"].append({"sup": b, "via": list(via), "cond": sorted(rel(n, sc))})

    recorded = {(a["sub"], a["sup"]) for a in arcs}
    derived = []
    for (a, b), ds in sorted(incl.items(), key=lambda kv: (idx[kv[0][0]], idx[kv[0][1]])):
        if a == b or (a, b) in recorded or not ds:
            continue
        via, sc = best(a, b)
        derived.append({"sub": a, "sup": b, "via": list(via), "cond": sorted(rel(a, sc))})

    # ---- exclusions: recorded, derived, and clashes with the order
    excl = [x for x in excl if x["a"] in idx and x["b"] in idx]
    disjoint, clashes = [], []
    for x in excl:
        for a in nodes:
            for da in ([((), frozenset())] if a == x["a"] else ders(a, x["a"])):
                for b in nodes:
                    for db in ([((), frozenset())] if b == x["b"] else ders(b, x["b"])):
                        sc = scopes.close(set(x.get("scope", ())) | set(da[1]) | set(db[1]))
                        if not scopes.ok(sc) or a == b:
                            continue
                        key = (min(a, b, key=idx.get), max(a, b, key=idx.get))
                        rec = a == x["a"] and b == x["b"]
                        disjoint.append({"a": key[0], "b": key[1], "by": [x["id"]] + list(da[0]) + list(db[0]), "cond": sorted(frozenset(sc) - own[a] - own[b]), "recorded": rec})
    best_dj = {}
    for d in disjoint:
        k = (d["a"], d["b"])
        if k not in best_dj or (not d["recorded"], len(d["cond"]), len(d["by"])) < (not best_dj[k]["recorded"], len(best_dj[k]["cond"]), len(best_dj[k]["by"])):
            best_dj[k] = d
    disjoint = sorted(best_dj.values(), key=lambda d: (not d["recorded"], idx[d["a"]], idx[d["b"]]))
    for d in disjoint:
        for a, b in ((d["a"], d["b"]), (d["b"], d["a"])):
            for via, sc in ders(a, b):
                tot = scopes.close(set(d["cond"]) | set(sc) | own[a] | own[b])
                if scopes.ok(tot):
                    clashes.append({"kind": "inclusion against exclusion", "sub": a, "sup": b, "via": list(via), "by": d["by"],
                                    "cond": sorted(frozenset(tot) - own[a] - own[b]), "hard": not (frozenset(tot) - own[a] - own[b])})
    for s in seps:
        if s["sub"] in idx and s["sup"] in idx:
            for via, sc in ders(s["sub"], s["sup"]):
                clashes.append({"kind": "inclusion against separation", "sub": s["sub"], "sup": s["sup"], "via": list(via), "by": [s["id"]],
                                "cond": sorted(rel(s["sub"], sc)), "hard": not rel(s["sub"], sc)})
    return {"order": order, "node": info, "frames": frames,
            "arcs": [{"id": a["id"], "sub": a["sub"], "sup": a["sup"], "cond": _arc_tokens(a), "note": a.get("cond", "")} for a in arcs],
            "derived": derived, "disjoint": disjoint, "clashes": clashes,
            "classes": [[n for n in nodes if cls[n] == r] for r in reps if sum(1 for n in nodes if cls[n] == r) > 1],
            "drawn": sorted({link[r]["via"][0] for r in parent if len(link[r]["via"]) == 1}
                            | {a["id"] for a in arcs if cls[a["sub"]] == cls[a["sup"]]}),
            "_incl": incl, "_own": own}


def leq(struct, a, b, unconditional=False):
    """Is a <= b derivable in an order_structure result?"""
    if a == b:
        return True
    ds = struct["_incl"].get((a, b), [])
    return any(not (frozenset(sc) - struct["_own"][a]) for _, sc in ds) if unconditional else bool(ds)


# ----------------------------------------------------------------------------- incidence tables
def incidence(objects, attrs, has, lacks, obj_arcs, attr_arcs, domain=None):
    """Closure of a signed incidence table under an order on the objects and one on the attributes.
    has / lacks: [{o, a, by, cond}].  obj_arcs: [{id, sub, sup}] (o below O: O has what o has; o lacks what O lacks).
    attr_arcs: [{id, sub, sup, cond, dom}] (a below b: has a => has b; lacks b => lacks a); an arc with dom 'd' is
    used only for the objects listed in domain['d'].  Returns {cells, conflicts}; a cell is
    {(o, a): {"v": 'has'|'lacks', "by": [...], "cond": [...], "stored": bool}}, or both verdicts on a conflict."""
    domain = domain or {}
    facts = {}

    def put(o, a, v, by, cond, stored):
        k = (o, a, v)
        new = {"v": v, "by": by, "cond": sorted(set(cond)), "stored": stored}
        if _n_cond(new["cond"]) > 1:
            return False
        old = facts.get(k)
        if old is None or (len(new["cond"]), not new["stored"], len(new["by"])) < (len(old["cond"]), not old["stored"], len(old["by"])):
            facts[k] = new
            return True
        return False

    for r in has:
        put(r["o"], r["a"], "has", [r["by"]], [r["cond"]] if r.get("cond") else [], True)
    for r in lacks:
        put(r["o"], r["a"], "lacks", [r["by"]], [r["cond"]] if r.get("cond") else [], True)
    changed = True
    while changed:
        changed = False
        for (o, a, v), f in list(facts.items()):
            for arc in attr_arcs:
                if arc.get("dom") and o not in domain.get(arc["dom"], ()):
                    continue
                extra = ["cond:" + arc["id"]] if arc.get("cond") else []
                if v == "has" and arc["sub"] == a:
                    changed |= put(o, arc["sup"], "has", f["by"] + [arc["id"]], f["cond"] + extra, False)
                if v == "lacks" and arc["sup"] == a:
                    changed |= put(o, arc["sub"], "lacks", f["by"] + [arc["id"]], f["cond"] + extra, False)
            for arc in obj_arcs:
                if v == "has" and arc["sub"] == o:
                    changed |= put(arc["sup"], a, "has", f["by"] + [arc["id"]], f["cond"], False)
                if v == "lacks" and arc["sup"] == o:
                    changed |= put(arc["sub"], a, "lacks", f["by"] + [arc["id"]], f["cond"], False)
    cells, conflicts = {}, []
    for o in objects:
        for a in attrs:
            h, l = facts.get((o, a, "has")), facts.get((o, a, "lacks"))
            if h and l:
                hard = not h["cond"] and not l["cond"]
                conflicts.append({"o": o, "a": a, "has": h, "lacks": l, "hard": hard})
                if hard:
                    continue
                cells[(o, a)] = h if len(h["cond"]) <= len(l["cond"]) else l       # the less conditional verdict stands
            elif h or l:
                cells[(o, a)] = h or l
    return {"cells": cells, "conflicts": conflicts}


def explore(attrs, struct, has_of, lacks_of, seps=(), compatible=None, min_support=2):
    """Single-premise exploration of 'a is a special case of b' over the attributes of one layer.
    has_of[a] / lacks_of[a]: {object: condition tokens}.  An object that has a and lacks b refutes a <= b.
    Returns counts and lists: recorded, derived, refuted (with the object or edge), candidates, undetermined."""
    compatible = compatible or (lambda s1, s2: True)
    rec = {(x["sub"], x["sup"]) for x in struct["arcs"]}
    sep = {(s["sub"], s["sup"]): s["id"] for s in seps}
    dj = {}
    for d in struct["disjoint"]:
        dj[(d["a"], d["b"])] = dj[(d["b"], d["a"])] = d
    out = {"recorded": [], "derived": [], "refuted": [], "candidates": [], "undetermined": 0}
    for a in attrs:
        for b in attrs:
            if a == b:
                continue
            if (a, b) in rec:
                out["recorded"].append([a, b])
            elif leq(struct, a, b):
                out["derived"].append([a, b])
            elif (a, b) in sep:
                out["refuted"].append({"sub": a, "sup": b, "how": "edge", "by": sep[(a, b)]})
            else:
                objs = [o for o in has_of.get(a, {}) if o in lacks_of.get(b, {}) and compatible(has_of[a][o], lacks_of[b][o])]
                if objs:
                    out["refuted"].append({"sub": a, "sup": b, "how": "object", "by": objs[0], "n": len(objs)})
                elif (a, b) in dj:
                    out["refuted"].append({"sub": a, "sup": b, "how": "exclusion", "by": dj[(a, b)]["by"][0], "cond": dj[(a, b)]["cond"]})
                else:
                    holders = list(has_of.get(a, {}))
                    if len(holders) >= min_support and all(o in has_of.get(b, {}) for o in holders):
                        out["candidates"].append({"sub": a, "sup": b, "support": len(holders), "objects": holders[:6]})
                    else:
                        out["undetermined"] += 1
    return out
