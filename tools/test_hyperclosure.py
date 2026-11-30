#!/usr/bin/env python3
"""Checks of tools/hyperclosure.py on hand-computed cases, and of the built data.  Run: python3 tools/test_hyperclosure.py"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import hyperclosure as hc

SC = hc.Scopes({"strong": ["weak"]}, [("x", "y"), ("weak", "anti")])
ST = ["a", "b", "c", "d"]          # a <= b <= c ;  d unrelated ; a <= d under scope x
PR = ["p", "q", "r"]               # p <= q ; r unrelated
incl_s = hc.inclusion_paths(ST, [{"id": "I1", "sub": "a", "sup": "b", "scope": []}, {"id": "I2", "sub": "b", "sup": "c", "scope": []},
                                 {"id": "I3", "sub": "a", "sup": "d", "scope": ["x"]}], SC)
incl_p = hc.inclusion_paths(PR, [{"id": "J1", "sub": "p", "sup": "q", "scope": []}], SC)

def cls(records, s, p, w="w"):
    return hc.classify(hc.cell_derivations(s, p, w, records, incl_s, incl_p, SC), SC)

def test_scopes():
    assert SC.close({"strong"}) == frozenset({"strong", "weak"})
    assert not SC.ok({"x", "y"}) and SC.ok({"x"}) and not SC.ok({"strong", "anti"})

def test_inclusions():
    assert hc.leq(incl_s, "a", "c")[0][0] == ("I1", "I2")
    assert hc.leq(incl_s, "c", "a") == []
    assert hc.leq(incl_s, "a", "d")[0][1] == frozenset({"x"})

def test_fires_goes_up():
    R = [{"id": "F", "S": "b", "P": "p", "heads": ["w"], "mod": "fires", "scope": []}]
    assert cls(R, "b", "p") == "fires" and cls(R, "c", "q") == "fires" and cls(R, "c", "p") == "fires"
    assert cls(R, "a", "p") == "uncharted" and cls(R, "b", "r") == "uncharted" and cls(R, "d", "p") == "uncharted"

def test_blind_goes_down():
    R = [{"id": "B", "S": "b", "P": "q", "heads": ["w"], "mod": "blind", "scope": []}]
    assert cls(R, "b", "q") == "blind" and cls(R, "a", "p") == "blind" and cls(R, "a", "q") == "blind"
    assert cls(R, "c", "q") == "uncharted" and cls(R, "b", "r") == "uncharted"

def test_fires_all_down_in_state_up_in_process():
    R = [{"id": "A", "S": "b", "P": "p", "heads": ["w"], "mod": "fires_all", "scope": []}]
    assert cls(R, "a", "q") == "fires_all" and cls(R, "b", "p") == "fires_all"
    assert cls(R, "c", "p") == "fires"            # only some state of the larger cluster is known to fire
    assert cls(R, "d", "p") == "uncharted"

def test_not_always_up_in_state_down_in_process():
    R = [{"id": "N", "S": "b", "P": "q", "heads": ["w"], "mod": "not_always", "scope": []}]
    assert cls(R, "c", "p") == "not_always" and cls(R, "a", "q") == "uncharted" and cls(R, "b", "r") == "uncharted"

def test_unary_records():
    R = [{"id": "U", "S": "b", "P": None, "heads": ["w"], "mod": "blind", "scope": []},
         {"id": "V", "S": None, "P": "q", "heads": ["v"], "mod": "blind", "scope": []}]
    assert all(cls(R, "a", p) == "blind" for p in PR) and cls(R, "c", "p") == "uncharted"
    assert all(cls(R, s, "p", "v") == "blind" for s in ST) and cls(R, "a", "r", "v") == "uncharted"

def test_mixed_split_conflict():
    F = {"id": "F", "S": "a", "P": "p", "heads": ["w"], "mod": "fires", "scope": []}
    N = {"id": "N", "S": "a", "P": "q", "heads": ["w"], "mod": "not_always", "scope": []}
    B = {"id": "B", "S": "c", "P": "q", "heads": ["w"], "mod": "blind", "scope": []}
    Bx = dict(B, scope=["x"]); Fy = dict(F, scope=["y"])
    assert cls([F, N], "a", "p") == "mixed"
    assert cls([F, B], "a", "p") == "conflict" and cls([F, B], "b", "q") == "conflict"
    assert cls([Fy, Bx], "a", "p") == "split"
    A = {"id": "A", "S": "c", "P": "p", "heads": ["w"], "mod": "fires_all", "scope": []}
    assert cls([A, N], "a", "p") == "conflict"     # every state of c fires inside p, yet some state of a never fires inside q >= p

def test_scope_blocks_transfer():
    R = [{"id": "B", "S": "d", "P": None, "heads": ["w"], "mod": "blind", "scope": ["y"]}]
    assert cls(R, "d", "p") == "blind" and cls(R, "a", "p") == "uncharted"   # a <= d only under x, incompatible with y

def test_requirement_rule():
    inc = hc.inclusion_paths(ST + ["e"], [{"id": "I1", "sub": "a", "sup": "b", "scope": []}], SC)
    syn = hc.requirement_records([{"id": "REQ", "witness": "w", "cluster": "a", "side": "S", "scope": []}],
                                 [{"id": "X", "a": "e", "b": "b", "scope": []}], inc, SC)      # w needs a, a <= b, e excludes b
    assert [(r["S"], r["mod"], r["by"]) for r in syn] == [("e", "blind", ["REQ", "X", "I1"])]
    assert hc.classify(hc.cell_derivations("e", "r", "w", syn, inc, incl_p, SC), SC) == "blind"
    assert hc.cell_derivations("a", "p", "w", syn, inc, incl_p, SC) == []

def test_triple_closure():
    T = [{"id": "C", "A": "a", "B": "p", "C": "b", "mod": "can", "scope": []}, {"id": "D", "A": "c", "B": "q", "C": "d", "mod": "cannot", "scope": []}]
    cl = hc.triple_closure(T, "can", "cannot", incl_s, incl_p, incl_s, SC)
    assert ("b", "q", "c") in cl and cl[("a", "p", "b")][0]["stored"]
    assert ("a", "p", "d") in cl and cl[("a", "p", "d")][0]["mod"] == "cannot"
    assert hc.triple_conflicts(cl, "can", "cannot", SC) == []
    T2 = T + [{"id": "E", "A": "a", "B": "p", "C": "d", "mod": "can", "scope": []}]
    assert ("a", "p", "d") in hc.triple_conflicts(hc.triple_closure(T2, "can", "cannot", incl_s, incl_p, incl_s, SC), "can", "cannot", SC)

def test_b_closure():
    E = [{"id": "h1", "tail": ["a", "b"], "head": ["c"]}, {"id": "h2", "tail": ["c"], "head": ["d"]}, {"id": "h3", "tail": ["c", "z"], "head": ["e"]}]
    reached, blocked = hc.b_closure(["a", "b"], E)
    assert set(reached) == {"a", "b", "c", "d"} and reached["d"] == (2, "h2") and blocked == [("h3", ["z"])]
    assert set(hc.b_closure(["a"], E)[0]) == {"a"}

def test_built_data():
    root = os.path.dirname(HERE)
    d = json.load(open(os.path.join(root, "data", "hypergraph_v3.json"), encoding="utf-8"))
    v26 = json.load(open(os.path.join(root, "data", "network_v2.6.json"), encoding="utf-8"))
    assert d["nodes"] == v26["nodes"] and d["edges"] == v26["edges"]            # the binary layer is v2.6, unchanged
    ids = {n["id"] for n in d["nodes"]}; eids = {e["id"] for e in d["edges"]}
    hid = [h["id"] for h in d["hyper"]]
    assert len(hid) == len(set(hid)) and not (set(hid) & eids)
    for h in d["hyper"]:
        assert set(h["tail"]) | set(h["head"]) <= ids and not (set(h["tail"]) & set(h["head"])) and h["reading"]
        assert set(h["scope"]) <= set(d["meta"]["hypergraph"]["scope_tokens"]) and set(h.get("supersedes", [])) <= eids
    c = d["closure"]
    assert c["v26_rule_settled"] == 469 and c["full"].get("conflict", 0) == 0 and c["stored"].get("conflict", 0) == 0
    assert c["full"]["charted"] + c["full"]["uncharted"] == c["tuples"] == 14 * 13 * 17
    n = sum(len(v) for v in d["cells"].values())
    assert n == c["full"]["charted"]
    assert sum(1 for v in d["cells"].values() for x in v.values() if x[1]) == c["stored"]["charted"]
    assert all(e["id"] in d["plain"] for e in d["edges"])                      # every binary edge has a plain reading
    assert d["cells"]["w-ncineq"]["s-tts|p-cov"][0] == "split" and d["cells"]["w-bell"]["s-ent|p-incompset"][0] == "mixed"
    assert d["cells"]["w-entw"]["s-ent|p-locc"][0] == "fires_all" and d["cells"]["w-entw"]["s-zerodisc|p-unitary"][0] == "blind"

def test_state_independent_record():
    # fires_all with an empty state slot: every state fires, in the named process cluster and above it
    R = [{"id": "U", "S": None, "P": "p", "heads": ["w"], "mod": "fires_all", "scope": []}]
    assert all(cls(R, s_, "p") == "fires_all" and cls(R, s_, "q") == "fires_all" for s_ in ST)
    assert cls(R, "a", "r") == "uncharted"
    # together with a blind record on a smaller process cluster nothing clashes; on the same cluster it is a conflict
    R2 = R + [{"id": "B", "S": "a", "P": "r", "heads": ["w"], "mod": "blind", "scope": []}]
    assert cls(R2, "a", "r") == "blind" and cls(R2, "a", "p") == "fires_all"
    R3 = R + [{"id": "B", "S": "a", "P": "q", "heads": ["w"], "mod": "blind", "scope": []}]
    assert cls(R3, "a", "p") == "conflict"

def test_witness_order():
    # v <= w: w fires wherever v does
    incl_w = hc.inclusion_paths(["v", "w", "u"], [{"id": "O1", "sub": "v", "sup": "w", "scope": []}], SC)
    def c(records, s_, p_, wit):
        return hc.classify(hc.cell_derivations(s_, p_, wit, records, incl_s, incl_p, SC, incl_w), SC)
    F = [{"id": "F", "S": "b", "P": "p", "heads": ["v"], "mod": "fires", "scope": []}]
    assert c(F, "b", "p", "v") == "fires" and c(F, "b", "p", "w") == "fires" and c(F, "c", "q", "w") == "fires"
    assert c(F, "b", "p", "u") == "uncharted"
    A = [{"id": "A", "S": "b", "P": "p", "heads": ["v"], "mod": "fires_all", "scope": []}]
    assert c(A, "a", "q", "w") == "fires_all"
    B = [{"id": "B", "S": "b", "P": "q", "heads": ["w"], "mod": "blind", "scope": []}]
    assert c(B, "a", "p", "v") == "blind" and c(B, "a", "p", "w") == "blind" and c(B, "a", "p", "u") == "uncharted"
    Hd = [{"id": "H", "S": "b", "P": "q", "heads": ["w"], "mod": "hidden", "scope": []}]
    assert c(Hd, "b", "q", "w") == "hidden" and c(Hd, "b", "q", "v") == "blind"       # the resource of w need not be the resource of v
    NA = [{"id": "N", "S": "b", "P": "q", "heads": ["w"], "mod": "not_always", "scope": []}]
    assert c(NA, "c", "p", "v") == "not_always" and c(NA, "c", "p", "w") == "not_always"
    # nothing moves against the order
    assert c(B, "a", "p", "u") == "uncharted" and c([dict(F[0], heads=["w"])], "b", "p", "v") == "uncharted"
    assert c([dict(B[0], heads=["v"])], "a", "p", "w") == "uncharted"
    # the derivation names the arc of the order
    d = hc.cell_derivations("b", "p", "w", F, incl_s, incl_p, SC, incl_w)[0]
    assert d["via"] == ["O1"] and not d["stored"]
    # without an order the engine behaves as in version 3.0
    assert hc.cell_derivations("b", "p", "w", F, incl_s, incl_p, SC) == []

def test_built_data_v31():
    root = os.path.dirname(HERE)
    path = os.path.join(root, "data", "hypergraph_v3.1.json")
    if not os.path.exists(path):
        return
    d = json.load(open(path, encoding="utf-8"))
    d0 = json.load(open(os.path.join(root, "data", "hypergraph_v3.json"), encoding="utf-8"))
    # everything of version 3.0 is present and unchanged
    assert d["nodes"][:len(d0["nodes"])] == d0["nodes"] and d["edges"][:len(d0["edges"])] == d0["edges"]
    h0 = {h["id"]: h for h in d0["hyper"]}; h1 = {h["id"]: h for h in d["hyper"]}
    assert all(h1[i] == h0[i] for i in h0)
    new_nodes = d["nodes"][len(d0["nodes"]):]; new_edges = d["edges"][len(d0["edges"]):]
    assert len(new_nodes) == 11 and len(new_edges) == 45 and len(h1) - len(h0) == 19
    assert all(n.get("round") == 5 for n in new_nodes) and all(e.get("round") == 5 and e["id"].startswith("PS") and e["check"] for e in new_edges)
    assert all(h1[i].get("round") == 5 and h1[i]["check"] for i in h1 if i not in h0)
    ids = {n["id"] for n in d["nodes"]}; eids = {e["id"] for e in d["edges"]}
    combos = {c["id"] for c in json.load(open(os.path.join(root, "data", "network_v2.6.json"), encoding="utf-8"))["combos"]}
    assert all(e["source"] in ids and e["target"] in ids and e["id"] in d["plain"] and e["refs"] is not None for e in d["edges"])
    for h in d["hyper"]:
        assert set(h["tail"]) | set(h["head"]) <= ids and h["reading"] and set(h["scope"]) <= set(d["meta"]["hypergraph"]["scope_tokens"])
        if h.get("round") == 5:                                                   # 'lifted from' names a binary edge, a hyperedge or a pathway row of v2.6
            assert all((f in eids) or (f in h1) or f in combos for f in h["from"]), (h["id"], h["from"])
    # every new node is connected
    deg = {n["id"]: 0 for n in new_nodes}
    for e in d["edges"]:
        for x in (e["source"], e["target"]):
            if x in deg: deg[x] += 1
    assert min(deg.values()) >= 1, deg
    # census: no conflict; no verdict of version 3.0 changes
    c = d["closure"]
    assert c["full"].get("conflict", 0) == 0 and c["stored"].get("conflict", 0) == 0 and c["v26_rule_settled"] == 469
    assert c["tuples"] == 14 * 14 * 20 and c["v30_compare"]["changed"] == [] and c["v30_compare"]["tuples"] == 3094
    for w, row in d0["cells"].items():
        for k, v in row.items():
            assert d["cells"][w][k][0] == v[0], (w, k)
    cl = lambda w, s_, p_: d["cells"][w].get(s_ + "|" + p_, ["uncharted"])[0]
    assert cl("w-lgi", "s-thermal", "p-luders") == "fires_all" and cl("w-lgi", "s-stab", "p-clifford") == "blind" and cl("w-lgi", "s-magic", "p-clifford") == "mixed"
    assert cl("w-nsit", "s-stab", "p-clifford") == "fires" and cl("w-nsit", "s-tts", "p-projE") == "blind" and cl("w-nsit", "s-ent", "p-cov") == "blind"
    assert cl("w-marg", "s-gauss", "p-gaussU") == "blind" and cl("w-marg", "s-ent", "p-incompset") == "fires" and cl("w-marg", "s-thermal", "p-pauli") == "fires_all"
    assert cl("w-sic", "s-gauss", "p-gaussU") == "blind" and cl("w-lgi", "s-gauss", "p-gaussU") == "uncharted"
    # every record that claims a numerical evaluation is named in the check script
    src = open(os.path.join(HERE, "check_round5.py"), encoding="utf-8").read()
    for x in new_edges + [h1[i] for i in h1 if i not in h0]:
        if "evaluated numerically" in x["check"]:
            assert any(x["id"] in line for line in src.splitlines() if "check(" in line), x["id"]
    # every reference of round 5 has a recorded verification level
    lv = d["meta"]["round5"]["reference_checks"]
    assert all(v in ("text", "abstract", "bib") for v in lv.values()) and len(lv) == 45
    cited = {r for x in new_edges + [h1[i] for i in h1 if i not in h0] for r in x["refs"]}
    assert set(lv) <= cited, set(lv) - cited                                    # every listed reference is cited by a record of the round

if __name__ == "__main__":
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    for t in tests:
        t(); print("ok ", t.__name__)
    print(len(tests), "checks passed")
