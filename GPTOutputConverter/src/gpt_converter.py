#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sat Aug 26 20:07:42 2023

@author: phapman
"""


import argparse
import re
import sys


# Constants
HEADER_REGEX = r"#+"


class GPTOutputConverter:    
    def __init__(self, input_file, batch=False, overwrite=False):
        self.input_file = input_file
        self.batch = batch
        self.overwrite = overwrite

    def read_file(self, file_path):
        with open(file_path, 'rb') as file:
            raw_data = file.read()
        try:
            return raw_data.decode('utf-8')
        except UnicodeDecodeError:
            return raw_data.decode('utf-8', errors='replace')

    def write_file(self, content, file_path):
        if self.overwrite:
            # Overwrite or create the file
            with open(file_path, 'w', encoding='utf-8', errors='replace') as f:
                f.write(content)
        else:
            # Output to stdout
            sys.stdout.write(content)

    def convert(self):
        raise NotImplementedError("This method should be overridden by subclass")


# LaTeX Delimiter Converter Class
class SimpleDelimiterConverter(GPTOutputConverter):
    def __init__(self, input_file, batch=False, overwrite=False, reverse=False):
        super().__init__(input_file, batch=batch, overwrite=overwrite)
        self.reverse = reverse
        
    def convert_math_symbols(self, content):
        """
        Convert LaTeX-style math delimiters \( ... \) to Markdown-style $ ... $.
        Capture the contents inside \( ... \) without adding additional spaces.
        
        Parameters:
            content (str): The original content containing LaTeX math expressions.
    
        Returns:
            str: The content with LaTeX math expressions converted to Markdown-style.
        """
        return re.sub(r'\\\((.*?)\\\)','$ \g<1> $', content)
    
    def convert(self):
        content = self.read_file(self.input_file)
    
        print(self.reverse)

        if self.reverse:
            print("reversing")
            content = self.reverse_simple_convert(content)
        else:
            content = self.forward_simple_convert(content)
            
        if self.overwrite:
            self.write_file(content, self.input_file)
        else:
            print(content)  # Write to stdout

    
    def forward_simple_convert(self, content):
        """
        Performs simple formatting: replaces \(...\) with $...$ and \[...\] with $$...$$.
        
        Parameters:
        - content (str): The content to be reformatted.
        
        Returns:
        - str: The reformatted content.
        """
        # Replace \( and \) with $ for inline equations
        content = self.convert_math_symbols(content)
    
        # Replace \[ and \] with $$ for display equations
        content = content.replace("\\[", "$$").replace("\\]", "$$")
        
        return content

    def reverse_simple_convert(self, content):
        """
        Reverse the conversion of Markdown math formulas to LaTeX style.
        
        Args:
            content (str): The input content with Markdown math formulas.
            
        Returns:
            str: The content with reversed conversion.
        """
        # Replace block $$ ... $$ with \[ ... \]    
        def replace_block(match):
            indentation = match.group(1)
            formula = match.group(2)
            return f"{indentation}\\[\n{formula}\n{indentation}\\]"
        
        content = re.sub(r"([ \t]*)\$\$\s*\n(.*?)\n\s*\$\$", replace_block, content, flags=re.S)
                         
        # Convert $...$ to \\(...\\)
        content = re.sub(r"\$\s*([^\$]+?)\s*\$", r"\\(\1\\)", content)
                         
        
        return content    
    
    
# Complex Converter Class
class ComplexConverter(GPTOutputConverter):
    def handle_header(self, line):
        level = len(re.match(HEADER_REGEX, line).group())
        
        # Handle '####' as a LaTeX paragraph
        if level == 4:
            return "\\paragraph{" + line[level:].strip() + "}\n"
        
        # Handle other levels as sections or subsections
        return "\\" + "sub" * (level - 1) + "section{" + line[level:].strip() + "}\n"


    def handle_list_item(self, line):
        return "\\item " + line[2:].strip() + "\n"
    
    def handle_bold_and_italic(self, line):
        # Handle bold text
        line = re.sub(r"\*\*(.*?)\*\*", r"\\textbf{\1}", line)
        # Handle italic text
        line = re.sub(r"\*(.*?)\*", r"\\textit{\1}", line)
        return line

    def convert(self, reverse=False):
        content = self.read_file(self.input_file)
        lines = content.split("\n")
        converted_lines = []
    
        for line in lines:
            # Handling headers
            if re.match(HEADER_REGEX, line):
                line = self.handle_header(line)
            # Handling list items
            elif line.startswith("- "):
                line = self.handle_list_item(line)
            
            # Handling bold and italic text
            line = self.handle_bold_and_italic(line)
    
            # Append the processed line to the output
            converted_lines.append(line)
    
        # Joining the lines and writing to the output file
        converted_content = "\n".join(converted_lines)
        self.write_file(converted_content, f"C_{self.input_file}")


# Command-line interface
if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='GPT Output Converter')
    parser.add_argument('input_file', type=str, help='Path to the input file.')
    parser.add_argument('--type', type=str, default='simple', choices=['simple', 'complex'], help='Type of conversion.')
    parser.add_argument('--batch', action='store_true', help='Enable batch processing for multiple files.')
    parser.add_argument('--overwrite', action='store_true', help='Overwrite existing output files.')
    parser.add_argument('-r', '--reverse', action='store_true', help='Perform reverse conversion for simple delimiters.')
    args = parser.parse_args()

    if args.type == 'simple':
        print(args.reverse)
        converter = SimpleDelimiterConverter(args.input_file, 
                                             batch=args.batch, 
                                             overwrite=args.overwrite, 
                                             reverse=args.reverse)
    elif args.type == 'complex':
        converter = ComplexConverter(args.input_file, batch=args.batch, overwrite=args.overwrite)

    converter.convert()
