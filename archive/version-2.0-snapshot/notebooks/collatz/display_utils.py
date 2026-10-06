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

#import pandas as pd
import json
from IPython.display import display, HTML
from collatz.math_utils import binp
from collatz.coll_utils import lmap

def prl(elements, format_str="", font_size="10px", color="white"):
    """
    Print a list of elements as a single line of HTML, with each element formatted according to the given format string and options.

    Parameters:
    - elements (list): The list of elements to be printed.
    - format_str (str, optional): A format specifier applied to each item. Defaults to an empty string.
    - font_size specifies font size
    - color is text color

    Returns:
    None: This function displays the formatted elements as HTML.
    """
    
    # Start the HTML string
    html_output = f'<div style="font-size: {font_size}; color: {color};">'
    
    # Format each element and add it to the HTML string
    formatted_elements = (format(element, format_str) for element in elements)
    html_output += " ".join(formatted_elements)
    
    # Close the div tag
    html_output += "</div>"
    
    # Display the HTML
    display(HTML(html_output))

def prll(element_list, format_str_lst=[], font_size="10px", color="white"):
    """
    Print a list of lists of elements as multiple lines of HTML, with each element formatted according to the given format string and options.

    Parameters:
    - element_list (list of lists): The list of lists where each inner list will be printed on a new line.
    - format_str_lst (list of str, optional): A list of format specifiers applied to each item in the corresponding list (given in order). Defaults to an empty list.
    - font_size (str): Specifies the font size.
    - color (str): Specifies the text color.

    Returns:
    None: This function displays the formatted elements as HTML.
    """
    # Start the HTML string
    html_output = f'<div><pre style="font-size: {font_size}; color: {color};">'


    # Iterate over each list in the list of lists
    for i, elements in enumerate(element_list):
        # Determine the format string: use the corresponding one or the last available if the list is shorter
        format_str = format_str_lst[i] if i < len(format_str_lst) else format_str_lst[-1] if format_str_lst else ""
        
        # Format each element in the current list using the determined format string
        formatted_elements = (format(element, format_str) for element in elements)
        
        # Join the formatted elements and add them to the HTML string, each list on a new line
        html_output += " ".join(formatted_elements) + "<br>"
    
    # Close the pre and div tags
    html_output += "</pre></div>"
    
    # Display the HTML
    display(HTML(html_output))
    
def print_tabular(data, format_str=""):
    """
    Print tabular list data with numbers aligned in neat columns, supporting rows of variable lengths.
    This function ensures all numbers are left-justified in their columns, accommodating non-standard format strings.

    Parameters:
    - data (list of lists): The tabular data, where each inner list is a row. Rows can have variable lengths.
    - format_str (str, optional): A format specifier applied to each item. Defaults to an empty string.

    Returns:
    None: This function prints the formatted data to the console.
    """
    # Determine the maximum number of columns
    max_columns = max(len(row) for row in data)
    
    # Calculate the maximum width needed for each column, correctly handling non-standard format strings
    column_widths = [max(len(format(row[i], format_str)) if i < len(row) else 0 for row in data) for i in range(max_columns)]

    for row in data:
        print(" ".join(f"{format(item, format_str):<{column_widths[i]}}" for i, item in enumerate(row)))


def print_tabular_html(data, format_str="", font_size="9px", color="white"):
    """
    Print tabular list data as HTML with customizable font size and color, supporting rows of variable lengths.
    This function ensures all numbers are aligned in neat columns, accommodating non-standard format strings.

    Parameters:
    - data (list of lists): The tabular data, where each inner list is a row. Rows can have variable lengths.
    - font_size (str, optional): CSS font size. Defaults to "14px".
    - color (str, optional): CSS color. Defaults to "black".
    - format_str (str, optional): A format specifier applied to each item. Defaults to an empty string.

    Returns:
    None: This function displays the formatted data as HTML.
    """
    # Start the HTML string for the table, applying font size and color directly to the table style
    html_output = f'<table style="border: 1px solid white; font-size: {font_size}; color: {color};">'
    
    # Data rows with text-align style applied to <td> elements for left-justification
    for row in data:
        html_output += "<tr>" + "".join(f"<td style='padding: 2px; text-align: left;'>{format(item, format_str)}</td>" for item in row) + "</tr>"
    
    html_output += "</table>"
    
    # Display the HTML
    display(HTML(html_output))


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

# print a list one line at a time
def lprint(l):
    for e in l:
        print(e)


# neatly print binary data
def bprint(*args, col=False):
    if len(args) == 0:
        raise TypeError("bprint requires at least one argument.")        
    if type(args[0]) == list and len(args) > 1:  
        for a in args:
            bprint(a, col=False)
    elif type(args[0]) == list and len(args) == 1:
        if col:
            lprint(lmap(binp, args[0]))
        else:
            print(lmap(binp, args[0]))
    elif len(args) > 1:
        l = list(args)
        if col: 
            lprint(lmap(binp, l))
        else:
            print(lmap(binp, l))
    else:
        print(binp(args[0]))
