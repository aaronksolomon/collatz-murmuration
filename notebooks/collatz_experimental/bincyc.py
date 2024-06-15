#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Oct 13 19:57:17 2023

@author: phapman
"""

class BinaryCycle:
    """Represents a binary cycle, which is cyclically invariant.
    
    Attributes:
        cycle_int (int): The integer representation of the canonical form of the binary cycle.
    """
    
    def __init__(self, initializer):
        """Initialize the binary cycle.
        
        Args:
            initializer (int or str or list): Can be an integer, a binary string, or a list.
        """
        if isinstance(initializer, int):
            self.cycle_int = initializer
        elif isinstance(initializer, str):
            self.cycle_int = int(initializer, 2)
        elif isinstance(initializer, list):
            self.cycle_int = int("".join(map(str, initializer)), 2)
        else:
            raise ValueError("Invalid type for initializer.")
        
        # Convert to canonical form
        self.cycle_int = self.to_canonical(self.cycle_int)
        
    @staticmethod
    def to_canonical(x):
        """Convert the integer representation to its canonical form.
        
        Args:
            x (int): The integer representation of a binary cycle.
        
        Returns:
            int: The canonical form.
        """
        # Implementation here
        return x  # Dummy return; replace with actual implementation
    
    def to_list(self):
        """Return the binary cycle as a list.
        
        Returns:
            list: The list representation of the binary cycle.
        """
        return [int(digit) for digit in bin(self.cycle_int)[2:]]
    
    def to_str(self):
        """Return the binary cycle as a string.
        
        Returns:
            str: The string representation of the binary cycle.
        """
        return bin(self.cycle_int)[2:]
    
    def get_length(self):
        """Return the length of the binary cycle.
        
        Returns:
            int: The length of the binary cycle.
        """
        return len(bin(self.cycle_int)[2:])
    
    def __str__(self):
        """String representation of the BinaryCycle instance.
        
        Returns:
            str: The string form of the binary cycle.
        """
        return self.to_str()
