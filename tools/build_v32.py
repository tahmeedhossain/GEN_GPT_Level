#!/usr/bin/env python3
"""build_v32.py - build version 3.2 (round 6: the audit notions, state sub-clusters, families inside a layer).

Same as:  GEN_VARIANT=3.2 python3 tools/build_v3.py
Writes data/hypergraph_v3.2.json, catalog/hyperedges_v3.2.md, catalog/round6_audit_and_families.md, v32.html
and the artifact variant under tools/_artifact/v32/.  The files of versions 3.0 and 3.1 are not touched.
"""
import os, runpy, sys

os.environ["GEN_VARIANT"] = "3.2"
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, here)
runpy.run_path(os.path.join(here, "build_v3.py"), run_name="__main__")
