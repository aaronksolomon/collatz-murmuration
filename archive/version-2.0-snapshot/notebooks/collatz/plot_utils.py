#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Collatz Plotting Module (plot.py)

This module provides functions for plotting Collatz-related data using matplotlib.

Available functions:
- plot_list(data): Plots a list of numbers using matplotlib.
-

@author: Aaron Solomon
Created: Fri Aug 4 20:10:47 2023
License: MIT (see LICENSE.txt for details)
"""

import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from collatz.math_utils import binp, log10
from bokeh.plotting import figure as figure_b, show as show_b
from bokeh.layouts import gridplot
from bokeh.models import ColumnDataSource, Span
from bokeh.io import save
from bokeh.embed import file_html
import numpy as np
import os
from datetime import datetime
import webbrowser
from PIL import Image
import colorsys

from typing import List, Optional
from bokeh.models import ColumnDataSource, Range1d, LinearAxis
from bokeh.palettes import all_palettes
from bokeh.palettes import Viridis256, Inferno256, Magma256, Plasma256, Cividis256, Turbo256

extended_palettes = {
    'Viridis256': Viridis256,
    'Inferno256': Inferno256,
    'Magma256': Magma256,
    'Plasma256': Plasma256,
    'Cividis256': Cividis256,
    'Turbo256': Turbo256
}

BOKEH_PLOT_DIR = "bokeh_plots"
IMAGE_DIR = "data_images"

# basic settings for macbook air and 28 inch screen
MAX_VIEW_HEIGHT = 960
MAX_VIEW_WIDTH = 1900

def adjust_brightness(color, min_brightness=0.5, add_saturation=0):
    """
    Adjusts the brightness of the given RGB color while maintaining the hue and ensuring
    that the new color has at least min_brightness as it's value

    Parameters:
        color (str): The color to invert in hex format (e.g., '#RRGGBB').
        min_brightness (float): The minimum brightness to ensure the color does not become too dark.
        
    Returns:
        str: The inverted color in hex format.
    """
    # Extract the red, green, and blue components from the hex color string
    r = int(color[1:3], 16) / 255.0  # Convert 'RR' to an integer and normalize
    g = int(color[3:5], 16) / 255.0  # Convert 'GG' to an integer and normalize
    b = int(color[5:7], 16) / 255.0  # Convert 'BB' to an integer and normalize
    
    # Convert the RGB color to HSV
    h, s, v = colorsys.rgb_to_hsv(r, g, b)
    
    # adjust the brightness (value) component
    new_v = 1.0 - v if v < min_brightness else v
    
    # adjust the saturation to ensure better visibility
    adjusted_s = min(1.0, s + add_saturation)
    
    # Convert the HSV color back to RGB
    r_inv, g_inv, b_inv = colorsys.hsv_to_rgb(h, adjusted_s, new_v)
    
    # Convert the RGB values back to a hex string
    return f"#{int(r_inv * 255):02x}{int(g_inv * 255):02x}{int(b_inv * 255):02x}"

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
    with plt.style.context({'figure.facecolor': 'black', 
                        'axes.facecolor': 'black', 
                        'axes.labelcolor': 'white', 
                        'xtick.color': 'white', 
                        'ytick.color': 'white', 
                        'axes.edgecolor': 'white'}):
        plt.plot(x, data)
    
        # Adding labels and title
        plt.xlabel('Index')
        plt.ylabel('Value')
        plt.title('List of Numbers')

        # Display the plot
        plt.show()


def plot_html_b(plot, name="Plot", temp=True):
    """
    Custom html generation and save function for Bokeh plots.

    Args:
    plot: (bokeh.plotting.figure.Figure): The Bokeh plot to be generated and saved.
    name: the name of the plot
    temp: if true, save the file to a temporary filename

    Creates an HTML file for the plot and opens it in a new browser tab.
    """
    # Generate a unique filename with a timestamp
    if temp:
        file_path = os.path.join(os.getcwd(), BOKEH_PLOT_DIR, "temp_plot.html")
    else:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{name}_{timestamp}.html"
        file_path = os.path.join(os.getcwd(), BOKEH_PLOT_DIR, filename)
    
    #set custom jinja2 template for plot (changinge background color):
    template = template = """
    {% block resources %}
        <style>
            html, body {
                background-color: #070707;
                box-sizing: border-box;
                display: flow-root;
                height: 100%;
                margin: 0;
                padding: 0;
            }
        </style>
        {{ bokeh_css if bokeh_css }} {# Bokeh CSS resources #}
        {{ bokeh_js if bokeh_js }}   {# Bokeh JS resources #}
    {% endblock %}
    """
      
    html_data = file_html(plot, template=template, title=name)

    # Write the HTML data to the file
    with open(file_path, 'w') as file:
        file.write(html_data)
        
    # Open the HTML in a new browser tab
    webbrowser.open('file://' + os.path.realpath(file_path))

def plot_image_b(image_path, x_start, x_range, y_range):
    """
    Plots an image using Bokeh with specified x and y axis ranges.

    Args:
        image_path (str): Path to the image file.
        x_start (int or float): The actual starting value of the x-axis.
        x_range (tuple): The range of the x-axis in the plot (start, end).
        y_range (tuple): The range of the y-axis in the plot (start, end).
    """
    # Load and convert the image to a NumPy array
    with Image.open(image_path) as img:
        my_image = np.array(img)

    # Convert the image data to a format that Bokeh can work with
    source = ColumnDataSource(data=dict(image=[my_image]))

    # Create a new plot
    p = figure(x_range=x_range, y_range=y_range)

    # Add the image glyph
    p.image(image='image', x=0, y=0, dw=x_range[1]-x_range[0], dh=y_range[1]-y_range[0], source=source)

    # Customizing the x-axis label
    p.xaxis.axis_label = f"X-axis starting from {x_start}"

    # Display the plot
    show_b(p)
    
def generate_parity_image(parity_seq_list, name="parity_image", temp=True):
    """
    Generate a grayscale image from binary data with 1s as grey and 0s as black.
    Open this image using the embed_image_open function which relies on webbrowser.

    Parameters:
    binary_data (list): The binary data to be converted into an image.
    width (int): The width of the image.
    height (int): The height of the image.

    Returns:
    Image: The generated grayscale image.
    """
    # Convert binary data to a NumPy array and reshape it to the desired size
    parity_array = np.array(parity_seq_list)

    # Map 1s to grey (128) and 0s to black (0)
    parity_array = np.where(parity_array == 1, 128, 0).astype(np.uint8)

    # Create an image from the array
    image = Image.fromarray(parity_array, 'L')

       
    if temp:
        image_path = os.path.join(os.getcwd(), IMAGE_DIR, "temp_image.png")
        url_path = os.path.join(os.getcwd(), IMAGE_DIR, "temp_image.html")
    else:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        image_name = f"{name}_{timestamp}.png"
        url_name = f"{name}_{timestamp}.html"
        image_path = os.path.join(os.getcwd(), IMAGE_DIR, image_name)
        url_path = os.path.join(os.getcwd(), IMAGE_DIR, url_name)

    
    image.save(image_path)

    embed_image_open(image_path, url_path)
    

def embed_image_open(image_path, file_url, open_page=True):
    """
    Embeds an image in an HTML file, saves it to a specified path,
    and then opens the file using the webbrowser module.

    Parameters:
    image_path (str): Path to the image file.
    file_url (str): File path where the HTML file will be saved.
    """
    # HTML template with an image tag
    html_template = f"""
    <!DOCTYPE html>
    <style>
            html, body {{
                background-color: #070707;
                box-sizing: border-box;
                display: flow-root;
                height: 100%;
                margin: 0;
                padding: 0;
            }}
    </style>
    <html>
    <head>
    <title>Image Display</title>
    </head>
    <body>
    <img src="{image_path}" alt="Image">
    </body>
    </html>
    """

    # Write the HTML to a file
    with open(file_url, 'w') as file:
        file.write(html_template)

    if open_page:
        # Open the file in the default web browser
        webbrowser.open('file://' + os.path.realpath(file_url))

def plot_bin_seq_b(sequences: List[List[int]], 
                   ratios: Optional[List[float]] = None, 
                   height: int = MAX_VIEW_HEIGHT, 
                   width: int = MAX_VIEW_WIDTH, 
                   max_square: bool = False) -> figure_b:
    """
    Create a Bokeh plot to visualize binary sequences. Uses plot_html_b to display the plot.

    Parameters:
    sequences (List[List[int]]): List of binary sequences to be visualized. 
        These are expected to all have the same length.
    ratios (Optional[List[float]]): List of ratios to overlay on the plot.
    height (int): Height of the plot.
    width (int): Width of the plot.
    max_square (bool): Adjust plot dimensions to maintain aspect ratio.

    Returns:
    figure: A Bokeh figure object representing the binary sequence plot.
    """
    import math

    n = len(sequences)
    seq_length = len(sequences[0])

    values, x_coords, y_coords = [], [], []
    for i, row_seq in enumerate(sequences):
        values.extend(row_seq)
        x_coords.extend([j + 0.5 for j in range(len(row_seq))])
        y_coords.extend([i + 0.5] * len(row_seq))

    colors = ["black" if val == 0 else "grey" for val in values]

    if max_square:
        hw_ratio = n / seq_length
        hw_ratio_max = MAX_VIEW_HEIGHT / MAX_VIEW_WIDTH
        if hw_ratio > hw_ratio_max:
            plot_height = MAX_VIEW_HEIGHT
            plot_width = math.floor(MAX_VIEW_HEIGHT / hw_ratio)
        else:
            plot_height = math.floor(MAX_VIEW_WIDTH * hw_ratio)
            plot_width = MAX_VIEW_WIDTH
    else:
        plot_height = height
        plot_width = width

    plot = figure_b(width=plot_width, height=plot_height, title="Binary Sequence Visualization",
                  x_axis_location="above")

    plot.background_fill_color = "#070707"  # Use a hex color code
    plot.border_fill_color = "#070707"  # Black color for the surrounding area
    
    source = ColumnDataSource(data=dict(x=x_coords, y=y_coords, value=values, color=colors))
    
    plot.rect(x="x", y="y", width=1, height=1, source=source, color="color", line_color=None)

    # Adjust grid and axis
    plot.grid.grid_line_color = None
    plot.axis.axis_line_color = "white"
    plot.axis.major_label_text_font_size = "10pt"
    plot.axis.major_tick_line_color = "white"
    plot.y_range.start = n + 1  # Setting start above the maximum y value
    plot.y_range.end = 0  # Setting end to 0

    # plot ratio overlay
    if ratios:
        # Define the range for the secondary y-axis (0 to 10)
        secondary_y_range = Range1d(start=0, end=1)

        # Add the secondary y-axis to the figure, on the right side
        plot.add_layout(LinearAxis(y_range_name="ratio_axis", axis_label="Ratio"), 'right')

        # Assign the secondary y-range to the figure
        plot.extra_y_ranges = {"ratio_axis": secondary_y_range}
        plot_list_b([ratios], fig=plot, y_range_name="ratio_axis", show=False)

        # Plot a horizontal white line at y = alpha = 0.63092975 on the extra y-axis
        alpha = 0.63092975
        plot.line([0, max_length], [alpha, alpha], color="white", y_range_name="ratio_axis")

    plot_html_b(plot)

    return plot
    
def plot_list_b(data_lists, highlight=None, width=900, height=600, circles=False, 
                legend=False, fig=None, x_range_name=None, y_range_name=None, 
                show=True, temp=True, inline=True, scale="linear",
                numcolors=0, palette='Turbo256'):
    """
    Plot multiple lists of numbers using Bokeh with highlighted values and improved legend handling.

    Args:
        data_lists (list of lists): A list containing multiple lists of numbers to be plotted. 
            If data_lists is 1 dimensional, then this list is used as the data.
        highlight (list of lists): A list of lists containing values to be highlighted for each corresponding data list.
        width (int): Width of the plot.
        height (int): Height of the plot.
        circles (bool): Whether to display circles on the plot points.
        legend (bool): Whether to display the legend.
        fig (bokeh.plotting.figure): An optional Bokeh figure object to plot on. If None, a new figure will be created.
        x_range_name (str): Optional name of the x-range to use from the figure's extra_x_ranges.
        y_range_name (str): Optional name of the y-range to use from the figure's extra_y_ranges.
        log_base: Optional if true, plot should be on log scale (log base ten applied to each value)
        numcolors (int): Number of colors to use.
        palette (str): Name of the Bokeh palette to use.

    Returns:
        bokeh.plotting.figure: The figure object with the plots.
    """
        
    # Use existing figure if provided, else create a new one
    if fig is None:
        p = figure_b(title="Serial Data Plot", x_axis_label='Index', y_axis_label='Value', y_axis_type=scale, width=width, height=height)
    else:
        p = fig

    x_range_name = x_range_name if x_range_name else 'default'
    y_range_name = y_range_name if y_range_name else 'default'
    
    # Check for 1-Dimensional list:
    if data_lists == []:
        data_lists = [[]]
    if not isinstance(data_lists[0], List):
        data_lists = [data_lists]

    data_set_count = len(data_lists)
    if numcolors == 0:
        numcolors = data_set_count if data_set_count > 2 else 3

    if palette in extended_palettes:
        all_colors = extended_palettes[palette]
        step = len(all_colors) // numcolors
        colors = [adjust_brightness(all_colors[i * step]) for i in range(numcolors)]
    else:
        raise ValueError(f"Palette '{palette}' not found in extended palettes.")
    
    # Looping through the lists of data and plotting them
    for i, data in enumerate(data_lists):
        x = list(range(len(data)))
        # Specify x and y range names if provided
        color = colors[i % len(colors)]
        p.line(x, data, legend_label=f"Values {i}", line_width=1, color=color, 
               x_range_name=x_range_name, 
               y_range_name=y_range_name)
        if circles:
            p.circle(x, data, legend_label=f"Values {i}", fill_color=None, line_color=color, 
                     x_range_name=x_range_name, 
                     y_range_name=y_range_name)

        # Highlighting values
        if highlight and len(highlight) > i:
            for value in highlight[i]:
                if value in data:
                    index = data.index(value)
                    p.circle(index, value, size=8, fill_color="yellow", line_color="red", legend_label=f"Highlight {i}",
                             x_range_name=x_range_name, 
                             y_range_name=y_range_name)

    # Adjusting legend
    if legend and i > 0: # only display if more than 1 data sequence to display.
        p.legend.location = "top_left"
    else:
        p.legend.visible = False

    #plot specifications
    p.background_fill_color = "#070707"  # Use a hex color code
    p.border_fill_color = "#070707"  # Black color for the surrounding area
    p.grid.grid_line_color = None
    p.axis.axis_line_color = "white"
    p.axis.major_label_text_font_size = "10pt"
    p.xaxis.major_label_text_color = "white"
    p.yaxis.major_label_text_color = "white"
    p.axis.major_tick_line_color = "white"
    p.xaxis.axis_label_text_color = "white"
    p.yaxis.axis_label_text_color = "white"
    p.title.text_color = "white"


    if show:
        if inline:
            show_b(p)
        else:
            plot_html_b(p, name="Serial Data Plot", temp=temp)
        
    # Return the figure object to allow further customization or rendering
    return p


def plot_xy_data_b(data_lists, highlight=None, width=900, height=600, circles=False, 
                   legend=False, fig=None, x_range_name=None, y_range_name=None, show=True, temp=True, inline=True):
    """
    Plot multiple lists of (x, y) data points using Bokeh, with highlighted values and improved legend handling.

    Args:
        data_lists (list of lists of tuples): A list containing multiple lists of (x, y) tuples to be plotted.
        highlight (list of tuples): A list containing tuples to be highlighted for each corresponding data list.
        width, height, circles, legend, fig, x_range_name, y_range_name, show, temp, inline: Same as in plot_list_b.

    Returns:
        bokeh.plotting.figure: The figure object with the plots.
    """
    # Use existing figure if provided, else create a new one
    if fig is None:
        p = figure_b(title="XY Data Plot", x_axis_label='X', y_axis_label='Y', width=width, height=height)
    else:
        p = fig

    # List of colors for plotting
    colors = ['red', 'blue', 'orange', 'purple', 'brown', 'pink', 'gray', 'cyan', 'magenta']

    x_range_name = x_range_name if x_range_name else 'default'
    y_range_name = y_range_name if y_range_name else 'default'
    
    # Looping through the lists of data and plotting them
    for i, data in enumerate(data_lists):
        x, y = zip(*data) # Unpack (x, y) points
        # Specify x and y range names if provided
        p.line(x, y, legend_label=f"Data {i}", line_width=1, color=colors[i % len(colors)],
               x_range_name=x_range_name, 
               y_range_name=y_range_name)
        if circles:
            p.circle(x, y, legend_label=f"Data {i}", fill_color=None, line_color=colors[i % len(colors)],
                     x_range_name=x_range_name, 
                     y_range_name=y_range_name)

        # Highlighting values
        if highlight and len(highlight) > i:
            for point in highlight[i]:
                if point in data:
                    p.circle(point[0], point[1], size=8, fill_color="yellow", line_color="red", legend_label=f"Highlight {i}",
                             x_range_name=x_range_name, 
                             y_range_name=y_range_name)

    # Adjusting legend
    if legend and i > 0: # only display if more than 1 data sequence to display.
        p.legend.location = "top_left"
    else:
        p.legend.visible = False

    #plot specifications
    p.background_fill_color = "#070707"  # Use a hex color code
    p.border_fill_color = "#070707"  # Black color for the surrounding area
    p.grid.grid_line_color = None
    p.axis.axis_line_color = "white"
    p.axis.major_label_text_font_size = "10pt"
    p.xaxis.major_label_text_color = "white"
    p.yaxis.major_label_text_color = "white"
    p.axis.major_tick_line_color = "white"
    p.xaxis.axis_label_text_color = "white"
    p.yaxis.axis_label_text_color = "white"
    p.title.text_color = "white"

    if show:
        if inline:
            show_b(p)
        else:
            plot_html_b(p, name="Serial Data Plot", temp=temp)

    return p

def plot_rule_line(y_val, fig=None, color='white', line_width=1):
    """
    Add a horizontal rule line at y_val to an existing Bokeh plot or create a new plot.

    Parameters:
    y_val (float): The y-coordinate for the rule line.
    fig (bokeh.plotting.figure.Figure, optional): An existing Bokeh figure to add the rule line to. Defaults to None.
    color (str, optional): The color of the rule line. Defaults to 'white'.

    Returns:
    bokeh.plotting.figure.Figure: The figure with the rule line added.
    """
    # Create a new figure if none is provided
    if fig is None:
        fig = figure_b()

    # Create and add the horizontal rule line
    rule_line = Span(location=y_val, dimension='width', line_color=color, line_width=line_width)
    fig.add_layout(rule_line)

    return fig

def plot_histogram(values):
    """
    Plots a histogram where each unique value in 'values' has its own bin and automatically
    calculates the bar width based on the smallest difference between unique values.

    Parameters:
    values (list): A list of numerical values.

    Returns:
    None: The function creates and displays a histogram plot.
    """
    # Finding unique values and their frequencies
    unique_values = sorted(set(values))
    frequencies = [values.count(value) for value in unique_values]

    # Calculate the minimum gap between consecutive unique values
    min_gap = min((b - a) for a, b in zip(unique_values[:-1], unique_values[1:]))
    
    # Calculate bar width as a bit less than the minimum gap to prevent bars from touching
    bar_width = min_gap * 0.9 if min_gap else 1  # Handle the case where there's only one unique value

    # Plotting the histogram
    plt.figure(figsize=(10, 6))
    plt.bar(unique_values, frequencies, width=bar_width, align='center', alpha=0.7)
    plt.xlabel('Unique Values')
    plt.ylabel('Frequency')
    plt.title('Histogram of Unique Values')
    #plt.xticks(unique_values)  # This ensures each unique value has its own tick on the x-axis
    plt.show()

    print(unique_values)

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




