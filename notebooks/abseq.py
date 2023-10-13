#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Sep  3 14:52:19 2023

@author: phapman
"""

from collatz.utilities import parity2

def collatz_Z0(a, b):
    """Apply the collatz-like transformation on b."""
    # Since b is even, directly divide by 2
    return (a // 2, b // 2)

def split_Zn(a, b):
    """Split the b value into b and a//2."""
    # After this operation, the new a is 2*a and b is even
    # Therefore, the next step must be a Collatz step.
    return 2 * a, b

def split_Zr(a, b):
    """Split the b value into b and b."""
    # After this operation, b is even (a + b is even as both are odd)
    # Therefore, the next step must be a Collatz step.
    return 2 * a, a + b

def ab_cycle(n):
    """Find the cycle for the given n, start value (a, b) = (3^n, 1)"""
    visited = set()
    Tau1 = []
    Tau2 = []
    
    a1 = 3**n
    (a, b) = (a1, 1)
    
    while (a, b) not in visited:
        visited.add((a, b))
        
        if (a == a1):
            Tau1.append(b)
        else:
            Tau2.append(b)
            
        a_p, b_p = parity2(a, b)
        
        print(f"{(a, b)}")
        
        # Apply transformation based on parity
        if (a_p, b_p) == (0, 0):  
            a, b = collatz_Z0(a, b)
        elif (a_p,b_p) == (0, 1):
            a, b = split_Zn(a, b)
        elif (a_p, b_p) == (1, 1):  
            a, b = split_Zr(a, b)
        elif (a_p, b_p) == (1, 0):
            a, b = split_Zn(a, b)
    
    return Tau1, Tau2

#%%

# Test with (27, 1)
Tau1, Tau2 = ab_cycle(3)
print(f"Tau1 sequence: {Tau1}")
print(f"Tau2 sequence: {Tau2}")

