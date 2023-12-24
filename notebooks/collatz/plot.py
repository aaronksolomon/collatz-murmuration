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
from bokeh.plotting import figure as figure_b, show as show_b
from bokeh.layouts import gridplot
from bokeh.models import ColumnDataSource
import numpy as np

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
    
		
# def plot_list_b(data_lists, plot_width=900, plot_height=600):
#     """
#     Plot multiple lists of numbers using Bokeh.

#     Args:
#         data_lists (list of lists): A list containing multiple lists of numbers to be plotted.

#     Returns:
#         None
#     """
#     # Creating a figure object
#     p = figure_b(title="List of Numbers", x_axis_label='Index', y_axis_label='Value', plot_width=plot_width, plot_height=plot_height)

#     # List of colors to be used for plotting
#     colors = ['red', 'green', 'blue', 'orange', 'purple', 'brown', 'pink', 'gray', 'cyan', 'magenta']

#     # Looping through the lists of data and plotting them
#     for i, data in enumerate(data_lists):
#         # Generating x-axis values based on the index of the list
#         x = range(len(data))

#         # Plotting the data
#         p.line(x, data, legend_label=f"Values {i}", line_width=2, color=colors[i % len(colors)])
#         p.circle(x, data, legend_label=f"Values {i}", fill_color=None, line_color=colors[i % len(colors)])

#     # Display the plot
#     show_b(p)
    

def plot_list_b(data_lists, highlight=None, width=900, height=600, circles=False):
    """
    Plot multiple lists of numbers using Bokeh with highlighted values.

    Args:
        data_lists (list of lists): A list containing multiple lists of numbers to be plotted.
        highlight (list of lists): A list of lists containing values to be highlighted for each corresponding data list.

    Returns:
        None
    """
    # Creating a figure object
    p = figure_b(title="List of Numbers", x_axis_label='Index', y_axis_label='Value', width=width, height=height)

    # List of colors to be used for plotting
    colors = ['red', 'green', 'blue', 'orange', 'purple', 'brown', 'pink', 'gray', 'cyan', 'magenta']

    # Looping through the lists of data and plotting them
    for i, data in enumerate(data_lists):
        # Generating x-axis values based on the index of the list
        x = list(range(len(data)))

        # Plotting the data
        p.line(x, data, legend_label=f"Values {i}", line_width=1, color=colors[i % len(colors)])
        if circles:
            p.circle(x, data, legend_label=f"Values {i}", fill_color=None, line_color=colors[i % len(colors)])

        # Highlighting values
        if highlight and len(highlight) > i:
            for value in highlight[i]:
                if value in data:
                    index = data.index(value)
                    p.circle(index, value, size=8, fill_color="yellow", line_color="red", legend_label=f"Highlight {i}")

    # Display the plot
    show_b(p)


def plot_points_b(points_list, line_width=1, circles=False):
    """
    Plots a list of points as a line with circles at each point using Bokeh.
    
    :param points: List of tuples, where each tuple represents a point (y, x)
    :param title: String, title of the plot
    :param line_width: Integer, width of the line connecting the points
    """
    
    # Create a new plot with a title and axis labels
    p = figure_b(title="Line plot", x_axis_label='X', y_axis_label='Y')

    # Unzip the list of points into two lists of y and x coordinates
    i = 0
    for points in points_list:
        xs, ys = zip(*points)

        line_label = "Line" + str(i)
        # Add a line renderer with legend and line thickness
        p.line(xs, ys, legend_label="Line", line_width=line_width)

        
        point_label = "Point" + str(i)
        # Add circle markers at each point on the line
        p.circle(xs, ys, fill_color="white", size=8, legend_label="Points")
        
        i += 1
    # Show the results
    show_b(p)

def plot_lines_b(line_matrix):
    # Prepare the output to be inline in the notebook
    
    # Store the plots in a list to layout them in a gridplot later
    plots = []
    
    for u, lines in enumerate(line_matrix):
        # Filter out lines that have less than two points as they can't form a line
        lines_to_plot = [line for line in lines if len(line) > 1]
        
        # Only proceed if there are lines to plot
        if lines_to_plot:
            # Create a new plot for the current 'u' value
            p = figure_b(width=900, height=600, title=f'Graph of Points for u={u}')
            p.xaxis.axis_label = 'X-axis'
            p.yaxis.axis_label = 'Y-axis'
    
            # Plot each line
            for line in lines_to_plot:
                x_values, y_values = zip(*line)
                p.line(x_values, y_values, line_width=2)
                p.circle(x_values, y_values, size=8, color="navy", alpha=0.5)
    
            # Add grid to the plot
            p.grid.grid_line_color = 'gray'
            
            # Add the individual plot to the list of plots
            plots.append(p)
    
    # Show the grid of plots
    show_b(gridplot(plots, ncols=1))  # Adjust ncols as per your preference for layout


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



def plot_bin_seq_b(sequences):
    """Create a Bokeh plot to visualize the sequences."""
    # Calculate the length of the longest sequence
    max_length = len(sequences[-1])
    
    # Flatten the sequences into a single list for plotting
    values = []
    for seq in sequences:
        # Repeat the sequence to match the length of the longest sequence
        repeated_seq = seq * (max_length // len(seq))
        values.extend(repeated_seq)

    # Create a grid for plotting
    x_coords = []
    y_coords = []
    for i, seq in enumerate(sequences):
        for j in range(max_length):
            x_coords.append(j + 0.5)  # Center the square in the cell
            y_coords.append(-i - 0.5)  # Negative to stack sequences vertically

    # Map values to colors
    colors = ["black" if val == 0 else "grey" for val in values]

    # Create Bokeh plot
    plot = figure_b(width=1000, height=500, title="Binary Sequence Visualization",
                  x_axis_location="above")
    
    source = ColumnDataSource(data=dict(x=x_coords, y=y_coords, value=values, color=colors))
    
    plot.rect(x="x", y="y", width=1, height=1, source=source, color="color", line_color=None)

    # Adjust grid and axis
    plot.grid.grid_line_color = None
    plot.axis.axis_line_color = "black"
    plot.axis.major_label_text_font_size = "10pt"
    plot.axis.major_tick_line_color = "black"
    
    
    show_b(plot)


