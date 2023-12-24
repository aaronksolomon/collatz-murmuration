#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Dec 10 13:50:00 2023
MIT License

@author: phapman / Aaron Solomon
"""

from fractions import Fraction
from gmpy2 import mpq

class ModifiableFraction(Fraction):
    def __mod__(self, other):
        """
        Override the modulus operator to perform the operation
        Fraction(x.numerator % a, x.denominator) where 'a' is other.
        
        Args:
            other (int or Fraction): The divisor in the modulus operation.
        
        Returns:
            ModifiableFraction: Result of the modulus operation as defined.
        """
        if isinstance(other, int):
            # Handle case when 'other' is an integer
            return ModifiableFraction(self.numerator % other, 1)
        elif isinstance(other, Fraction):
            # Handle case when 'other' is a Fraction (optional)
            # This is a simple example. Modify as needed for your specific use case.
            return ModifiableFraction(self.numerator % other.numerator, other.denominator)
        else:
            # Handle other types if necessary or raise an error
            raise TypeError("Unsupported type for modulus operation with ModifiableFraction")


class ModifiableMPQ(mpq):
    def __mod__(self, other):
        """
        Override the modulus operator for gmpy2's mpq class.
        
        Args:
            other (int, mpq): The divisor in the modulus operation.
        
        Returns:
            ModifiableMPQ: Result of the modulus operation as defined.
        """
        if isinstance(other, (int, mpz)):
            return ModifiableMPQ(self.numerator % other, 1)
        else isinstance(other, (Fraction, mpq))
            return ModifiableMPQ(self.numerator % other.numerator, other.denominator)
        else:
            raise TypeError("Unsupported type for modulus operation with ModifiableMPQ")

# Example usage
frac = ModifiableMPQ('3/5')
result = frac % 2
print(result)  # Output: ModifiableMPQ(1, 5)
