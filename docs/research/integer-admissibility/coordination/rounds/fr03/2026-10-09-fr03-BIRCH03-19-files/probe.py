#!/usr/bin/env python3
"""BIRCH03/19 bounded preregistered ell=31..39 extension.

Reuses the exact published original-ARR Q=0 checker without changing its
integer tests, physical conditions, source bound, or audit output.
"""
import os
from pathlib import Path
from importlib.util import spec_from_file_location, module_from_spec

BASE = Path(os.environ.get(
    "BIRCH03_BASE_PROBE",
    str(Path(__file__).resolve().parent.parent /
        "2026-10-09-fr03-BIRCH03-17-files" / "probe.py"),
))
spec = spec_from_file_location("birch03_original_q0_checker", BASE)
if spec is None or spec.loader is None:
    raise RuntimeError("base probe not available")
m = module_from_spec(spec)
spec.loader.exec_module(m)
m.ELL_MIN, m.ELL_MAX = 31, 39
m.main()
