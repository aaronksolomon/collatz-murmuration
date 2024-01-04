#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Dec 30 13:34:00 2023
MIT License

integer class for high speed operations, especially parity check for collatz calculations

@author: phapman / Aaron Solomon
"""

import gmpy2
from gmpy2 import mpz

class FastInt:
    def __init__(self, val, par):
        self.val = mpz(val)
        self.parity = par  # True for odd, False for even

    def __add__(self, other):
        """Define addition."""
        new_val = self.val + other.val 
        new_par = self.parity ^ other.parity
        return FastInt(new_val, new_par)
        
        # raise TypeError("Addition only supported between ParityTriple objects")

    def __mul__(self, other):
        """Define multiplication."""
        new_val = self.val * other.val 
        new_par = self.parity & other.parity
        return FastInt(new_val, new_par)

    def __and__(self, other):
        """Define & operator"""
        new_val = self.val & other.val
        new_par = self.parity & other.parity
        return FastInt(new_val, new_par)

    def __or__(self, other):
        """Define & operator"""
        new_val = self.val ^ other.val
        new_par = self.parity ^ other.parity         
        return FastInt(new_val, new_par)

    def __str__(self):
        return str(self.val)
        
    @staticmethod
    def is_even(x):
        return not x.parity

    @staticmethod
    def is_odd(x):
        return x.parity



# class FastInt1(mpz):
#     def __new__(cls, val, par):
#         obj = mpz.__new__(cls, val)
#         obj.parity = par  # True for odd, False for even
#         return obj

#     def __add__(self, other):
#         """Define addition."""
#         new_val = mpz.__add__(self, other)
#         new_par = self.parity ^ other.parity
#         return FastInt(new_val, new_par)

#     def __mul__(self, other):
#         """Define multiplication."""
#         new_val = mpz.__mul__(self, other)
#         new_par = self.parity & other.parity 
#         return FastInt(new_val, new_par)

#     def __and__(self, other):
#         """Define & operator"""
#         new_val = self.val & other.val
#         new_par = self.parity & other.parity
#         return FastInt(new_val, new_par)

#     def __or__(self, other):
#         """Define & operator"""
#         new_val = self.val ^ other.val
#         new_par = self.parity ^ other.parity         
#         return FastInt(new_val, new_par)

#     def __floordiv__(self, other):
#         """Define floor division."""
#         new_val = mpz.__floordiv__(self, other)
#         new_par = new_val.bit_test(0)  # True if odd, False if even
#         return FastInt(new_val, new_par)

#     def __mod__(self, other):
#         """Define modulo."""
#         new_val = mpz.__mod__(self, other)
#         new_par = new_val.bit_test(0)  # True if odd, False if even
#         return FastInt(new_val, new_par)

#     @staticmethod
#     def is_even(x):
#         return not x.parity

#     @staticmethod
#     def is_odd(x):
#         return x.parity

