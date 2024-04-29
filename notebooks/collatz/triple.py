#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Aug 24 19:57:40 2023

@author: phapman
"""
from collatz.math_utils import even, odd, parity

def triple_val(triple):
    a, b, n = triple
    return a * n + b

def in_Znorm(triple):
    a, b, n = triple
    assert(odd(a))
    x = triple_val(triple)
    # test if x = an + b is in Znorm = Z(2a, b) the normal parity set. 
    return parity(x) == parity(b)
    
def in_Zrev(triple):
    a, b, n = triple
    assert(odd(a))
    x = triple_val(triple)
    # test if x = an + b is in Zrev = Z(2a, a + b) the reverse parity set. 
    return parity(x) != parity(b)

def collatz_transform_triple(triple):
    a, b, n = triple
    assert(even(a))
    
    if even(b):
        new_a = a // 2
        new_b = b // 2
        new_n = n
    else:
        new_a = 3 * a + 1
        new_b = 3 * b + 1
        new_n = n

    return (new_a, new_b, new_n)


def split_transform_triple(triple):
    a, b, n = triple
    assert(odd(a))
    
    new_a = 2 * a
    
    if in_Znorm(triple): 
        b_new = b
    else:
        b_new = b + a
        
    if even(n):
        n_new = n // 2
    else:
        n_new = (n - 1) // 2
    return (new_a, b_new, n_new)


