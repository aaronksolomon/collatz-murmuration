#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Aug 20 18:22:22 2023

@author: phapman
"""

def cefn(x):
    if x % 2 == 0:
        return x // 2
    else:
        return 3 * x - 1

def csn(x, n):
    assert x < 0, "x must be negative"
    sequence = [x]
    for _ in range(n):
        x = cefn(x)
        sequence.append(x)
    return sequence
