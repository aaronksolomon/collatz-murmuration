#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Jul 23 09:55:58 2023
color.py part of collatz project.
a system for identifying a labeling integers with a "collatz color"
@author: phapman
"""

from collatz.math_utils import mod9, mod6, even, tri


def _ipython_display():
    try:
        from IPython.display import HTML, display
    except ImportError as exc:
        raise ImportError("ColInt.display requires optional dependency 'IPython'.") from exc
    return display, HTML
     
class UnknownColorError(Exception):
    def __init__(self, color):
        message = f"Color '{color}' is unknown."
        super().__init__(message)
                                               
class ColInt:
    # Define color constants
    RED = "RED"
    REDGREEN = "REDGREEN"
    DEEPGREEN = "DEEPGREEN"
    BLUEGREEN = "BLUEGREEN"
    BLUE = "BLUE"
    GREEN = "GREEN"
    AQUAMARINE = "AQUAMARINE"
    WHITE = "WHITE"
    BLACK = "BlACK"
    
    # Define all colors in a set
    COLORS = frozenset({RED, REDGREEN, DEEPGREEN, BLUE, BLUEGREEN, GREEN, AQUAMARINE, WHITE, BLACK})

    # Define color mappings based on mod 9 (used if a number is even).
    MOD9_COLORS = {
        0: RED,
        1: BLUE,
        2: BLUEGREEN,
        3: RED,
        4: BLUE,
        5: REDGREEN,
        6: RED,
        7: BLUE,
        8: DEEPGREEN
    }
    
    # Define color mappings for mod 6 (used if a number is odd).
    # Note this is only defined if number is odd, so 0, 2, 4 are not defined.
    # Note that a color is RED if it is a multiple of three.
    MOD6_COLORS = {
        1: BLACK,
        3: RED,
        5: WHITE
    }

    # Define modset, the collections of modular representations for each color type
    MODSET9 = {
        GREEN:      frozenset({2, 5, 8}),
        AQUAMARINE: frozenset({1, 2, 4, 7, 8}),
        BLUE:       frozenset({1, 4, 7}),
        BLUEGREEN:  frozenset({2}),
        REDGREEN:   frozenset({5}),
        DEEPGREEN:  frozenset({8})
    }    
    
    MODSET6 = {
        RED:    frozenset({3}),
        BLACK:  frozenset({1}),
        WHITE:  frozenset({5})
    }
        
    # Define color hex values
    COLOR_HEX_VALUES = {
        RED: "#f24b3a",
        REDGREEN: "#c77dbf",
        DEEPGREEN: "#34eb5b",
        BLUEGREEN: "#47c5d6",
        BLUE: "#5262f7",
        WHITE: "#ffffff",
        BLACK: "#525252"
    }

    
    @classmethod
    def pair(cls, val):
        color = cls.color(val)
        return (val, color)

    @classmethod
    def color(cls, val):
        if even(val):
            
            mval = mod9(val)
            return cls.MOD9_COLORS[mval]
        
        else:
            
            mval = mod6(val)
            return cls.MOD6_COLORS[mval]

    @classmethod
    def hex_color(cls, val):
        color = cls.color(val)
        return cls.COLOR_HEX_VALUES[color]
    
    @classmethod
    def modset6(cls, color):
        if color not in cls.COLORS:
            raise UnknownColorError(color)
        
        return cls.MODSET6[color]
    
    @classmethod
    def modset9(cls, color):
        if color not in cls.COLORS:
            raise UnknownColorError(color)
            
        return cls.MODSET9[color]
        
    @classmethod
    def iscolor(cls, val, color):
        if color not in cls.COLORS:
            raise UnknownColorError(color)
        
        if even(val):
            return mod9(val) in cls.MODSET9.get(color, frozenset())
        
        else:
            return mod6(val) in cls.MODSET6.get(color, frozenset())
    
    @classmethod
    def isred(cls, val):
        return tri(val) 

    @classmethod
    def iswhite(cls, val):
        return mod6(val) in cls.MODSET6[cls.WHITE] 

    @classmethod
    def isblack(cls, val):
        return mod6(val) in cls.MODSET6[cls.BLACK] 
    
    @classmethod
    def isgreen(cls, val):
        return mod9(val) in cls.MODSET9[cls.GREEN]
    
    @classmethod
    def isblue(cls, val):
        return mod9(val) in cls.MODSET9[cls.BLUE]
    
    @classmethod
    def isaqua(cls, val):
        return mod9(val) in cls.MODSET9[cls.AQUAMARINE]
    
    @classmethod
    def isredgreen(cls, val):
        return mod9(val) in cls.MODSET9[cls.REDGREEN]
    
    @classmethod
    def isdeepgreen(cls, val):
        return mod9(val) in cls.MODSET9[cls.DEEPGREEN]
    
    @classmethod
    def isbluegreen(cls, val):
        return mod9(val) in cls.MODSET9[cls.BLUEGREEN]
    
    @classmethod
    def display(cls, val):
        color = cls.hex_color(val)
        display, HTML = _ipython_display()
        display(HTML(f'<span style="color:{color};">{cls.pair(val)}</span>'))
    
        
