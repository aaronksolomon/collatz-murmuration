#!/usr/bin/env python3
"""ASPEN03: preregistered exact-rational seam-safe prior comparison.

This is a finite formula check, not a trajectory enumeration. Run from repository
without installing dependencies, using the published sibling ASPEN03/05 files.
The PINE03-S5 comparison is explicitly conditional pending peer review.
"""
import sys
from pathlib import Path
from fractions import Fraction as F
from math import comb

sibling=Path(__file__).resolve().parent.parent / "2026-10-09-fr03-ASPEN03-05-files"
sys.path.insert(0,str(sibling))
from aspen03_matching import evaluate
from aspen03_capacity import THRESHOLD

print("ell,CP1_Q4ceil,PINE_Q4_cap,better_Q4ceil,joint_labels,unmatched_ceil,K_original,K_trim,K_prior_trim")
for ell in range(24,60):
    orig,raw,N,mono,k,n=evaluate(ell)
    prior=F(comb(ell+4,4)) if ell>=42 else None
    better=min(orig,prior) if prior is not None else orig
    def matching(Q4,trim):
        v=(THRESHOLD-Q4-F(trim)-mono)/(2*N)
        return max(0,v.numerator//v.denominator+1)
    ceil=lambda a: (a.numerator-1)//a.denominator+1
    print(ell,ceil(orig),int(prior) if prior is not None else "",
      ceil(better),N,ceil(mono),k,matching(orig,166),matching(better,166),sep=",")
