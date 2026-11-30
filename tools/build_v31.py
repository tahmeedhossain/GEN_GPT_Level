#!/usr/bin/env python3
"""build_v31.py - build version 3.1 (round 5: probability structure).

Runs tools/build_v3.py with GEN_VARIANT=3.1.  Writes data/hypergraph_v3.1.json,
catalog/hyperedges_v3.1.md and v31.html.  The version 3.0 files are not touched.

Run from the repository root:  python3 tools/build_v31.py
"""
import os, runpy

os.environ["GEN_VARIANT"] = "3.1"
runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "build_v3.py"), run_name="__main__")
