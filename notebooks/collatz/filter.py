#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Aug  9 18:26:49 2023

@author: phapman
"""

from collatz.color import ColInt
from collatz.math_utils import odd

class Filter:
    @staticmethod
    def max(max_value):
        return lambda node: node.val <= max_value

    @staticmethod
    def color(colorlist):
        return lambda node: any(ColInt.iscolor(node.val, color) for color in colorlist)
    
    @staticmethod
    def odd():
        """Create a filter function that filters nodes with odd values.

        Returns:
            function: A filter function that takes a node as input and returns True if the node's value is odd.
        """
        return (lambda x: odd(x.val))
