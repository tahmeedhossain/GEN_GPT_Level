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

# ----------------------------------------------------------------------------- families.py (version 3.2)
def _toy_family():
    import families as fam
    sc = hc.Scopes({}, [("cv", "odd")])
    nodes = ["top", "mid", "twin", "leaf", "side", "lone", "wide", "light", "disc"]
    arcs = [{"id": "F1", "sub": "mid", "sup": "top", "scope": []}, {"id": "F2", "sub": "leaf", "sup": "mid", "scope": []},
            {"id": "F3", "sub": "twin", "sup": "mid", "scope": []}, {"id": "F3", "sub": "mid", "sup": "twin", "scope": []},
            {"id": "F4", "sub": "side", "sup": "top", "scope": [], "cond": "in a special setup"},
            {"id": "F5", "sub": "light", "sup": "wide", "scope": ["cv"]},           # light is a cv notion: unconditional for light
            {"id": "F6", "sub": "wide", "sup": "disc", "scope": ["odd"]},           # holds in odd dimension only
            {"id": "F7", "sub": "leaf", "sup": "side", "scope": [], "cond": "in another setup"}]
    excl = [{"id": "X", "a": "top", "b": "lone", "scope": []}]
    seps = [{"id": "S", "sub": "side", "sup": "top"}]
    return fam, fam.order_structure(nodes, arcs, excl, seps, sc, ["mid"], {"light": ["cv"]})

def test_families_order():
    fam, st = _toy_family()
    n = st["node"]
    assert n["mid"]["parent"] == "top" and n["mid"]["depth"] == 1 and n["leaf"]["parent"] == "mid" and n["leaf"]["depth"] == 2
    assert n["twin"]["equiv"] == ["mid"] and n["twin"]["depth"] == 1 and st["classes"] == [["mid", "twin"]]
    assert st["order"].index("mid") < st["order"].index("twin") < st["order"].index("leaf")          # the representative first, then its equivalent, then the special cases
    assert n["side"]["parent"] == "top" and n["side"]["cond"] == ["cond:F4"]                          # conditional link
    assert n["light"]["parent"] == "wide" and n["light"]["cond"] == []                               # the scope of the arc is intrinsic to the smaller node
    assert "parent" in n["wide"] and n["wide"]["parent"] is None                                     # wide is not nested in disc: light, inside wide, is not in disc
    assert fam.leq(st, "leaf", "top", unconditional=True) and not fam.leq(st, "side", "top", unconditional=True) and fam.leq(st, "side", "top")
    assert not fam.leq(st, "light", "disc")                                                          # cv and odd are incompatible: nothing follows
    assert {(d["sub"], d["sup"]) for d in st["derived"]} >= {("leaf", "top"), ("twin", "top"), ("leaf", "twin")}
    assert not any(d["sub"] == "leaf" and d["sup"] == "top" and d["cond"] for d in st["derived"])
    # leaf <= side <= top uses two conditions in words and is not a derivation; leaf <= top holds through mid
    assert all(len([t for t in sc if t.startswith("cond:")]) <= 1 for ds in st["_incl"].values() for _, sc in ds)
    fr = {f["top"]: f for f in st["frames"]}
    assert fr["top"]["members"] == ["top", "mid", "twin", "leaf", "side"] and fr["mid"]["members"] == ["mid", "twin", "leaf"] and fr["mid"]["level"] == 1
    assert fr["wide"]["members"] == ["wide", "light"] and "lone" not in fr and "disc" not in fr
    for f in st["frames"]:                                                                           # a frame is a block of consecutive nodes
        i = st["order"].index(f["top"])
        assert st["order"][i:i + len(f["members"])] == f["members"]
    dj = {(d["a"], d["b"]): d for d in st["disjoint"]}
    assert dj[("top", "lone")]["recorded"] and not dj[("mid", "lone")]["recorded"] and ("leaf", "lone") in dj
    assert [c["hard"] for c in st["clashes"]] == [False] and st["clashes"][0]["by"] == ["S"]         # conditional inclusion next to its counterexample
    assert set(st["drawn"]) == {"F1", "F2", "F3", "F4", "F5"}

def test_families_incidence():
    fam, st = _toy_family()
    arcs = [{"id": "E1", "sub": "a", "sup": "b"}, {"id": "E2", "sub": "b", "sup": "c"}, {"id": "E3", "sub": "c", "sup": "q", "cond": "x", "dom": "full"}]
    inc = fam.incidence(["m", "M", "n"], ["a", "b", "c", "q"], [{"o": "m", "a": "a", "by": "H"}], [{"o": "n", "a": "b", "by": "L2"}],
                        [{"id": "O", "sub": "m", "sup": "M"}], arcs, {"full": ["M"]})
    c = inc["cells"]
    assert inc["conflicts"] == []
    assert c[("m", "a")]["stored"] and c[("m", "b")]["v"] == "has" and c[("m", "b")]["by"] == ["H", "E1"] and not c[("m", "b")]["stored"]      # up the attribute order
    assert c[("M", "a")]["v"] == "has" and c[("M", "a")]["by"] == ["H", "O"] and c[("M", "c")]["v"] == "has"                                # up the object order
    assert c[("n", "a")]["v"] == "lacks" and c[("n", "a")]["by"] == ["L2", "E1"] and ("n", "c") not in c                                    # lacks goes down, not up
    assert c[("M", "q")]["cond"] == ["cond:E3"] and ("m", "q") not in c                                                                     # the arc with a domain is used for M only
    bad = fam.incidence(["M"], ["a", "b"], [{"o": "M", "a": "a", "by": "H"}], [{"o": "M", "a": "b", "by": "L"}], [], arcs[:1])
    assert sorted((x["o"], x["a"], x["hard"]) for x in bad["conflicts"]) == [("M", "a", True), ("M", "b", True)] and bad["cells"] == {}

def test_families_explore():
    fam, st = _toy_family()
    has = {"mid": {"o1": [], "o2": [], "o3": []}, "leaf": {"o1": []}, "wide": {"o1": [], "o2": [], "o3": []}, "disc": {"o4": []}}
    lacks = {"top": {"o4": []}, "side": {"o1": []}}
    x = fam.explore(["top", "mid", "leaf", "side", "lone", "disc", "wide"], st, has, lacks, [{"id": "S2", "sub": "disc", "sup": "lone"}], min_support=3)
    assert ["mid", "top"] in x["recorded"] and ["side", "top"] in x["recorded"] and ["leaf", "top"] in x["derived"]
    ref = {(r["sub"], r["sup"]): r for r in x["refuted"]}
    assert ref[("disc", "lone")]["how"] == "edge" and ref[("mid", "side")]["how"] == "object" and ref[("disc", "top")]["by"] == "o4"
    assert ref[("lone", "top")]["how"] == "exclusion" and ref[("mid", "lone")]["how"] == "exclusion"       # mid <= top and top excludes lone
    assert [(k["sub"], k["sup"]) for k in x["candidates"]] == [("mid", "wide"), ("wide", "mid")]         # the same three objects have both

def test_built_data_v32():
    root = os.path.dirname(HERE)
    path = os.path.join(root, "data", "hypergraph_v3.2.json")
    if not os.path.exists(path):
        return
    d = json.load(open(path, encoding="utf-8"))
    d1 = json.load(open(os.path.join(root, "data", "hypergraph_v3.1.json"), encoding="utf-8"))
    # everything of version 3.1 is present and unchanged
    assert d["nodes"][:len(d1["nodes"])] == d1["nodes"] and d["edges"][:len(d1["edges"])] == d1["edges"]
    h1 = {h["id"]: h for h in d1["hyper"]}; h2 = {h["id"]: h for h in d["hyper"]}
    assert all(h2[i] == h1[i] for i in h1)
    assert all(d["plain"][k] == v for k, v in d1["plain"].items()) and all(d["witnesses"][k] == v for k, v in d1["witnesses"].items())
    new_nodes = d["nodes"][len(d1["nodes"]):]; new_edges = d["edges"][len(d1["edges"]):]; new_h = [h2[i] for i in h2 if i not in h1]
    assert (len(new_nodes), len(new_edges), len(new_h)) == (42, 86, 47), (len(new_nodes), len(new_edges), len(new_h))
    assert all(n.get("round") == 6 for n in new_nodes) and all(e.get("round") == 6 and e["id"].startswith("AU") and e["check"] for e in new_edges)
    assert [e["id"] for e in new_edges] == ["AU%d" % i for i in range(1, 87)] and all(h.get("round") == 6 and h["check"] for h in new_h)
    ids = {n["id"] for n in d["nodes"]}; eids = {e["id"] for e in d["edges"]}
    assert all(e["source"] in ids and e["target"] in ids and e["id"] in d["plain"] for e in d["edges"])
    for h in d["hyper"]:
        assert set(h["tail"]) | set(h["head"]) <= ids and h["reading"] and set(h["scope"]) <= set(d["meta"]["hypergraph"]["scope_tokens"])
        if h.get("round") == 6:
            assert all((f in eids) or (f in h2) for f in h["from"]), (h["id"], h["from"])
    deg = {n["id"]: 0 for n in new_nodes}
    for e in d["edges"]:
        for x in (e["source"], e["target"]):
            if x in deg: deg[x] += 1
    for h in d["hyper"]:
        for x in h["tail"] + h["head"]:
            if x in deg: deg[x] += 1
    assert min(deg.values()) >= 2, sorted(deg.items(), key=lambda kv: kv[1])[:3]                    # every new node has at least two records
    # every notion of the audit of version 3.1 has a node
    done = d["meta"]["round6"]["audit_done"]
    assert len(done) == 16 and all(set(v.split(", ")) <= ids for v in done.values())
    # census: no conflict; no verdict of version 3.1 is reversed
    c = d["closure"]
    assert c["full"].get("conflict", 0) == 0 and c["stored"].get("conflict", 0) == 0 and c["v26_rule_settled"] == 469
    assert c["tuples"] == 24 * 16 * 23 and c["v31_compare"]["tuples"] == 14 * 14 * 20
    ch = {(w, k): (a, b) for w, k, a, b in c["v31_compare"]["changed"]}
    assert set(ch) == {("w-steer", "s-ent|p-incompset"), ("w-steer", "s-coh|p-incompset"), ("w-steer", "s-discord|p-incompset")} and set(ch.values()) == {("fires", "mixed")}
    for w, row in d1["cells"].items():
        for k, v in row.items():
            assert d["cells"][w][k][0] == v[0] or (w, k) in ch, (w, k)
    cl = lambda w, s_, p_: d["cells"][w].get(s_ + "|" + p_, ["uncharted"])[0]
    assert cl("w-bell", "s-bellnl", "p-incompset") == "fires_all" and cl("w-bell", "s-pureent", "p-incompset") == "fires_all" and cl("w-bell", "s-steerable", "p-incompset") == "mixed"
    assert cl("w-steer", "s-steerable", "p-incompset") == "fires_all" and cl("w-steer", "s-ent", "p-incompset") == "mixed" and cl("w-bell", "s-graph", "p-incompset") == "fires_all"
    assert cl("w-wig", "s-boundmagic", "p-clifford") == "blind" and cl("w-magicw", "s-boundmagic", "p-clifford") == "fires_all" and cl("w-kcbs", "s-boundmagic", "p-clifford") == "blind"
    assert cl("w-mandel", "s-fock", "p-nongauss") == "fires_all" and cl("w-mandel", "s-cohst", "p-nongauss") == "blind" and cl("w-mandel", "s-squeezed", "p-nongauss") == "mixed"
    assert cl("w-mandel", "s-thermal", "p-nongauss") == "blind" and cl("w-entw", "s-cohst", "p-locc") == "blind" and cl("w-eur", "s-thermal", "p-incompset") == "fires_all"
    assert cl("w-bell", "s-squeezed", "p-gaussU") == "blind" and cl("w-causal", "s-coh", "p-switch") == "fires" and cl("w-bell", "s-boundmagic", "p-clifford") == "uncharted"
    tk = {(t["a"], t["b"], t["c"]): t["mod"] for t in c["task"]}
    assert tk[("s-ent", "p-incompset", "t-selftest")] == "achieves" and tk[("s-pcl", "p-locc", "t-teleport")] == "cannot_achieve" and tk[("s-boundmagic", "p-clifford", "t-mbqc")] == "cannot_achieve"
    assert [(t["a"], t["c"]) for t in c["task_splits"]] == [("s-bound", "t-teleport"), ("s-cohE", "t-bcast")]
    tr = {(t["a"], t["b"], t["c"]): t["mod"] for t in c["transform"]}
    assert tr[("s-cohst", "p-linopt", "s-ent")] == "cannot_create" and tr[("s-fock", "p-linopt", "s-ent")] == "can_create" and tr[("s-pneg", "p-gaussU", "s-ent")] == "can_create"
    # families
    F, layers = d["families"], ["axiom", "model", "state", "process", "witness", "effect", "task"]
    assert sorted(F) == sorted(layers)
    for L in layers:
        fl = F[L]
        assert sorted(fl["order"]) == sorted(n["id"] for n in d["nodes"] if n["type"] == L)
        assert not any(k["hard"] for k in fl["clashes"])
        for a in fl["arcs"]:
            e = next(e for e in d["edges"] if e["id"] == a["id"])
            assert {e["source"], e["target"]} == {a["sub"], a["sup"]} and e["status"] in ("theorem", "definition", "derived")
        for f in fl["frames"]:
            i = fl["order"].index(f["top"])
            assert fl["order"][i:i + len(f["members"])] == f["members"] and len(f["members"]) > 1
        for i in fl["order"]:
            fi = fl["node"][i]
            assert (fi["parent"] is None) == (fi["depth"] == 0) and all(v in eids for v in fi["via"])
            if fi["parent"]:
                assert fl["node"][fi["parent"]]["depth"] == fi["depth"] - 1
        assert set(fl["drawn"]) <= eids and all(i in eids for i, _ in fl["not_admitted"])
    sn = F["state"]["node"]
    assert sn["s-bellnl"]["parent"] == "s-steerable" and sn["s-steerable"]["parent"] == "s-ent" and sn["s-ent"]["parent"] == "s-discord" and sn["s-pureent"]["depth"] == 4
    assert sn["s-fock"]["parent"] == "s-wneg" and sn["s-wneg"]["parent"] == "s-pneg" and sn["s-wneg"]["cond"] == ["cv"] and sn["s-cohst"]["cond"] == []
    assert not any(x["sub"] == "s-fock" and x["sup"] == "s-magic" for x in F["state"]["derived"])            # cv and odd-d do not compose
    en = F["effect"]["node"]
    assert en["e-ghz"]["depth"] == 5 and en["e-munc"]["equiv"] == ["e-incomp"] and en["e-steer"]["cond"] == ["cond:B6"] and en["e-bell"]["parent"] == "e-nojoint"
    # model x effect table
    I = d["incidence"]
    assert I["tensions"] == [] and len(I["raw_conflicts"]) == 12
    for k, v in I["cells"].items():
        o, a = k.split("|")
        assert o in ids and a in ids and v[0] in ("has", "lacks") and (v[2][0] == "def" or all(x in eids for x in v[2]))
    g = lambda o, a: I["cells"].get(o + "|" + a, [None])[0]
    assert g("m-spekkens", "e-steer") == "has" and g("m-spekkens", "e-bell") == "lacks" and g("m-gaussian", "e-ctx") == "lacks" and g("m-stab-even", "e-bell") == "has"
    assert g("m-sepqt", "e-ks") == "has" and g("m-sepqt", "e-steer") == "lacks" and g("m-classical", "e-ghz") == "lacks" and g("m-boxworld", "e-zeno") is None
    x = F["effect"]["explore"]
    for r in x["refuted"]:
        if r["how"] == "object":
            assert g(r["by"], r["sub"]) == "has" and g(r["by"], r["sup"]) == "lacks" and not I["cells"][r["by"] + "|" + r["sub"]][3] and not I["cells"][r["by"] + "|" + r["sup"]][3]
    for k in x["candidates"]:
        assert k["support"] >= 3 and all(g(o, k["sub"]) == "has" and g(o, k["sup"]) == "has" for o in k["objects"])
    assert sorted((k["sub"], k["sup"]) for k in x["candidates"] if not k["theory"]) == sorted(
        [("e-ksdep", "e-ks"), ("e-ctx", "e-ks"), ("e-ctx", "e-ksdep"), ("e-ctx", "e-nojoint")])
    assert all(F[L]["explore"]["candidates"] == [] for L in ("state", "process", "witness"))
    assert {(r["s"], r["w"]) for r in d["refine"]} >= {("s-ent", "w-bell"), ("s-ent", "w-steer"), ("s-magic", "w-kcbs"), ("s-magic", "w-wig")}
    # every record that claims a numerical evaluation is named in the check script
    src = open(os.path.join(HERE, "check_round6.py"), encoding="utf-8").read()
    import re
    names = " ".join(line for line in src.splitlines() if "check(" in line)
    for rec in new_edges + new_h:
        if "evaluated numerically" in rec["check"]:
            assert re.search(r"(?<![A-Za-z0-9])" + re.escape(rec["id"]) + r"(?![0-9A-Za-z-])", names), rec["id"]
    # every reference of round 6 has a recorded verification level and is cited
    lv = d["meta"]["round6"]["reference_checks"]
    assert all(v in ("abstract", "bib") for v in lv.values()) and len(lv) == 76
    cited = {r for rec in new_edges + new_h for r in rec["refs"]}
    assert set(lv) <= cited, set(lv) - cited

if __name__ == "__main__":
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    for t in tests:
        t(); print("ok ", t.__name__)
    print(len(tests), "checks passed")
