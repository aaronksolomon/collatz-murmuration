#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# SPDX-License-Identifier: GPL-3.0-or-later
"""
Created on Sun Aug 15 17:00 2021
Python code for the 3x+1 problem and sequencing

License: GPL-3.0-or-later. See COPYING and COPYRIGHT.md.

@author: Aaron Solomon phapman
"""

import time
import numpy as np
import math as math
import random as rand
import json
import bisect
    

def indices(lst, v):
    """
    Returns the indices of all occurrences of a value in a list.

    Parameters
    ----------
    lst : list
        The list to search.
    v : any
        The value to find.

    Returns
    -------
    list
        A list of indices where the value occurs in the list.
    """
    return [idx for idx, element in enumerate(lst) if element == v]

def insert_unique(sorted_list, element):
    """
    Inserts an element into a sorted list while maintaining the list's sorted order,
    only if the element is not already in the list.

    Args:
    sorted_list (list): A list that is already sorted.
    element (int/float/str): The element to be inserted into the sorted list.

    Returns:
    bool: True if the element was inserted, False if it was already present.
    """
    insert_position = bisect.bisect_left(sorted_list, element)
    if insert_position == len(sorted_list) or sorted_list[insert_position] != element:
        sorted_list.insert(insert_position, element)
        return True
    return False
  
def filtered_range(base_range, exclusion):
    """
    Parameters
    ----------
    base_range : range
        The range of numbers to be iterated over.

    exclusion : function
        A boolean-valued function that takes a single value from base_range and 
        returns True if the value should be excluded, and False otherwise.

    Returns
    -------
    generator
        A generator that iterates over base_range, excluding the values for which 
        exclusion returns True.
    """
    return (x for x in base_range if not exclusion(x))
    
#%% helper functions for mapping onto lists and arrays
def lmap(f, l):
    return list(map(f, l))
    
def amap(f, a):
    return np.array(list(map(f, a)))

def first(l):
    return l[0]
    
# identity function id
id = lambda x: x
    
def wait(x):
    time.sleep(x)
    
# file operations:
def save_list_to_file(my_list, filename):
    """
    Writes each element of a list to a file, one element per line.
    
    Parameters:
        my_list (list): The list of elements to write to the file.
        filename (str): The name of the file to which the list will be written.
        
    Returns:
        None
    """
    # Open the file in write mode
    with open(filename, 'w') as f:
        # Iterate through each element in the list
        for element in my_list:
            # Convert the element to a string and write it to the file followed by a newline
            f.write(str(element) + '\n')

def save_to_json_file(data, filename):    
    with open(filename, 'w') as f:
        json.dump(data, f, indent=4)

      


