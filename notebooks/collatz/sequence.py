#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sat Jul 22 09:45:44 2023

MIT License. See license file.

@author: Aaron Solomon

Binary odd/even Sequences functions 
"""

import random

def random_binary(n, u):
    """
    Generate a random binary list with n places and u 1's.
    
    Parameters:
    - n (int): The total number of places in the binary string.
    - u (int): The number of 1's in the binary string.
    
    Returns:
    - list: A random binary list of length n with u 1's.
    """
    # Create a list with u 1's and (n-u) 0's
    template = [1] * u + [0] * (n - u)
    
    # Shuffle the list randomly
    random.shuffle(template)
    
    return template

def generate_sequences(n, k):
    """
    Generates all binary sequences of length n with k ones.
    
    :param n: Length of the sequence.
    :param k: Number of ones in the sequence.
    :return: List of all binary sequences of length n with k ones.
    """
    result = []
    
    def backtrack(start, sequence, ones_left):
        # Base case: if no more ones to place, add the sequence to the result
        if ones_left == 0:
            binary_string = ''.join(sequence)
            result.append(int(binary_string, 2))
            return
        
        # Place a 1 in each position and recurse
        for i in range(start, n):
            sequence[i] = '1'
            backtrack(i + 1, sequence, ones_left - 1)
            sequence[i] = '0'  # backtrack

    # Initialize sequence with all zeros
    sequence = ['0'] * n
    backtrack(0, sequence, k)

    return result
