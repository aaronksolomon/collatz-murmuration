#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Aug  9 19:12:38 2023

@author: phapman
"""

from collections.abc import Iterable
from collatz.console import console
from rich.style import Style
from collatz.utilities import lmap, binp

def highlight_display(obj, criterion, *args, **kwargs):
    """
    Prints the object with special highlighting for elements that meet the given criterion.

    Parameters
    ----------
    obj : iterable or any
        The object to print. If iterable, each element will be printed on a new line.
    criterion : function
        A boolean function that determines whether an element should be highlighted.
    args : tuple
        Positional arguments to pass to console.print.
    kwargs : dict
        Keyword arguments to pass to console.print.

    Returns
    -------
    None
    """

    style = kwargs.get('style', '')

    # If the provided style is an instance of the Style class, convert it to a string
    if isinstance(style, Style):
        style = str(style)

    highlight_style = style + " black on white"

    # Check if obj is iterable
    if isinstance(obj, Iterable):
        for item in obj:
            if criterion(item):
                console.print(item, style=highlight_style, *args, **kwargs)
            else:
                console.print(item, style=style, *args, **kwargs)
    else:
        if criterion(obj):
            console.print(obj, style=highlight_style, *args, **kwargs)
        else:
            console.print(obj, style=style, *args, **kwargs)

#%% print a list one line at a time
def lprint(l):
    for e in l:
        print(e)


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