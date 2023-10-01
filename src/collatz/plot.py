#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""

Collatz Plotting Module (plot.py)

This module provides functions for plotting Collatz-related data using matplotlib.

Available functions:
- plot_list(data): Plots a list of numbers using matplotlib.

@author: Aaron Solomon
Created: Fri Aug  4 20:10:47 2023
License: MIT (see LICENSE.txt for details)


"""

import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from collatz.utilities import binp


def plot_list(data):
    """
    Plot a list of numbers using matplotlib.

    Args:
        data (list): The list of numbers to be plotted.

    Returns:
        None
    """
    # Generating x-axis values based on the index of the list
    x = range(len(data))

    # Plotting the data
    plt.plot(x, data)

    # Adding labels and title
    plt.xlabel('Index')
    plt.ylabel('Value')
    plt.title('List of Numbers')

    # Display the plot
    plt.show()
    

def bin_graph(ax, number, y_height):
    """
    Display a number in binary as a sequence of black rectangles for 1s and white space for 0s.

    Parameters:
        ax (matplotlib.axes.Axes): The Axes object to draw on.
        number (int): The number to represent in binary.
        y_height (float): The y-coordinate of the bottom of the rectangles.

    Returns:
        None
        
    Example:
        # Usage example
        fig, ax = plt.subplots()
        bin_graph(ax, 5, 0)
        plt.show()
    """
    binary_rep = binp(number)
    for i, bit in enumerate(binary_rep):
        x_start = i
        x_end = i + 1
        color = 'black' if bit == '1' else 'white'
        plot_rectangle(ax, x_start, x_end, y_height, y_height + 1, color)



def plot_rectangle(ax, x_start, x_end, y_start, y_end, color):
    """
    Plot a rectangle with the given coordinates and color.

    Parameters:
        ax (matplotlib.axes.Axes): The Axes object to draw on.
        x_start (float): The x-coordinate of the bottom-left corner of the rectangle.
        x_end (float): The x-coordinate of the top-right corner of the rectangle.
        y_start (float): The y-coordinate of the bottom-left corner of the rectangle.
        y_end (float): The y-coordinate of the top-right corner of the rectangle.
        color (str): The color of the rectangle.

    Returns:
        None
    """
    rectangle = Rectangle((x_start, y_start), x_end - x_start, y_end - y_start, facecolor=color)
    ax.add_patch(rectangle)


# Example usage:
# fig, ax = plt.subplots()
# bin_graph(ax, 5, 0)
# plt.show()

