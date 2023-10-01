#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sat Aug 26 17:52:32 2023

@author: phapman
"""

import os
import argparse

def convert_latex_delimiters(input_path, alt_eq=False):
    with open(input_path, 'r') as infile:
        content = infile.read()

    content = content.replace(r"\(", "$")
    content = content.replace(r"\)", "$")
    
    if alt_eq:
        content = content.replace(r"\[", "$$")
        content = content.replace(r"\]", "$$")
    else:
        content = content.replace(r"\[", r"\begin{equation}")
        content = content.replace(r"\]", r"\end{equation}")

    output_path = "L_" + os.path.basename(input_path)
    with open(output_path, 'w') as outfile:
        outfile.write(content)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Convert LaTeX delimiters in given text files.')
    parser.add_argument('files', type=str, nargs='+', help='List of files to process')
    parser.add_argument('--alt_eq', action='store_true', help='Use $$ instead of equation environment for display math')
    args = parser.parse_args()

    for f in args.files:
        convert_latex_delimiters(f, args.alt_eq)
