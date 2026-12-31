#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# SPDX-License-Identifier: GPL-3.0-or-later
"""
Collatz Output Module (output.py)

Output and display functions for the collatz explore project 

Available functions:
- print_tabular: Print tabular list data with numbers aligned in neat columns.

@author: Aaron Solomon / phapman
Created: Thursday January 18, 2024 8:48pm PST
License: GPL-3.0-or-later. See COPYING and COPYRIGHT.md.
"""

from collatz.coll_utils import lmap
from collatz.math_utils import binp


def _ipython_display():
    try:
        from IPython.display import HTML, display
    except ImportError as exc:
        raise ImportError(
            "HTML display helpers require optional dependency 'IPython'."
        ) from exc
    return display, HTML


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
    
    display, HTML = _ipython_display()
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
    
    html_output += "</pre></div>"

    display, HTML = _ipython_display()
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
    
    display, HTML = _ipython_display()
    display(HTML(html_output))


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


def block_gallery_frame(patterns: dict[str, str]):
    """Return a display table for labeled `A/B` block patterns."""
    import pandas as pd

    from collatz.cycle_analysis import block_pattern_frame, is_ab_candidate
    from collatz.cycles import a_run_lengths_between_b_blocks

    rows = []
    for label, pattern in patterns.items():
        frame = block_pattern_frame(pattern.count("A"), pattern.count("B")).set_index("block_pattern")
        parity = tuple(int(bit) for bit in frame.loc[pattern, "parity"])
        is_ab = is_ab_candidate(parity)
        rows.append({
            "label": label,
            "display_label": f"{label} (AB)" if is_ab else label,
            "is_ab": is_ab,
            "blocks": pattern,
            "bits": frame.loc[pattern, "parity"],
            "a_runs_between_b": a_run_lengths_between_b_blocks(pattern),
            "min_x": frame.loc[pattern, "min_boundary_x"],
        })
    return pd.DataFrame(rows)


def style_ab_rows(frame, *, flag_column: str = "is_ab"):
    """Bold rows flagged as the AB candidate in notebook display tables."""
    if flag_column not in frame:
        return frame

    def _row_style(row):
        style = "font-weight: bold;" if bool(row[flag_column]) else ""
        return [style] * len(row)

    return frame.style.apply(_row_style, axis=1)


def style_research_table(frame, *, hide_index: bool = True, min_width_px: int = 120):
    """Return a notebook-friendly table with readable research column headers."""
    styler = frame.style.set_table_styles(
        [
            {
                "selector": "th",
                "props": [
                    ("min-width", f"{min_width_px}px"),
                    ("white-space", "nowrap"),
                    ("text-align", "left"),
                ],
            },
            {
                "selector": "td",
                "props": [
                    ("min-width", f"{min_width_px}px"),
                    ("white-space", "nowrap"),
                    ("text-align", "left"),
                ],
            },
        ]
    )
    return styler.hide(axis="index") if hide_index else styler


_PLOT_UTIL_EXPORTS = {
    "CYCLE_AXIS_COLOR",
    "CYCLE_DARK_BG",
    "CYCLE_GAP_COLOR",
    "CYCLE_LINE_COLOR",
    "CYCLE_MAX_COLOR",
    "CYCLE_MIN_COLOR",
    "apply_cycle_dark_theme",
    "plot_cycle_profile",
    "plot_cycle_sawtooth",
    "plot_x_with_rho",
}


def __getattr__(name: str):
    """Lazily preserve old plot helper imports without requiring viz deps."""
    if name not in _PLOT_UTIL_EXPORTS:
        raise AttributeError(f"module {__name__!r} has no attribute {name!r}")

    try:
        from collatz import plot_utils
    except ImportError as exc:
        raise ImportError(
            f"{name} requires optional visualization dependencies; install with "
            "`uv sync --dev --extra viz`."
        ) from exc

    return getattr(plot_utils, name)
