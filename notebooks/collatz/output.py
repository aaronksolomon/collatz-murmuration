#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Collatz Output Module (output.py)

Output and display functions for the collatz explore project 

Available functions:
- print_tabular: Print tabular list data with numbers aligned in neat columns.

@author: Aaron Solomon / phapman
Created: Thursday January 18, 2024 8:48pm PST
License: MIT (see LICENSE.txt for details)
"""

import pandas as pd
 # generic setting. perhaps 

def print_tabular(data):
    """
    Print tabular list data with numbers aligned in neat columns.
    A quick simple function with low overhead and no parameters.
    wraps output.

    Parameters:
    data (list of lists): The tabular data, where each inner list is a row.

    Returns:
    None: This function prints the formatted data to the console.
    """
    # Determine the maximum width needed for each column
    column_widths = [max(len(str(item)) for item in column) for column in zip(*data)]

    for row in data:
        # Print each row with the specified column widths
        print(" ".join(f"{item:<{width}}" for item, width in zip(row, column_widths)))

        
def print_tabular_pd(data, width=100):
    """
    uses pandas to creat a dataframe of data which should be a list of lists 
    """
    pd.options.display.width = width
    df = pd.DataFrame(data)
    print(df)
    
    
    

# Example usage
# data = [
#     [1, 2, 3, 4],
#     [1, 100, 200, 300]
# ]
# print_tabular(data)
