#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Aug 16 18:40:18 2023

@author: phapman
"""

from collatz.math_utils import odd, even, mod3
import networkx as nx
import matplotlib.pyplot as plt

# ** NOTE ** this remains unimplemented in version 2.0 may wish to continue in some form using PowerCosets

EDGE_COLOR = {
    'Cyclic-Collatz': 'red',
    'Cyclic-NonCollatz': 'blue',
    'Transition-Collatz': 'green',
    'Transition-NonCollatz': 'purple'
}

LAMBDA_LAYER_SEPARATION = 100  # Horizontal separation between lambda layers
TAU_SEPARATION = 5  # Vertical separation between tau elements in the same layer


class GenGraph:
    def __init__(self, lambda_lattice):
        """
        Initialize a GenGraph from a LambdaLattice object.
        
        Parameters:
            lambda_lattice (LambdaLattice): The LambdaLattice to build the graph from.
        """
        self.graph = nx.DiGraph()
        self.build_graph(lambda_lattice)
        
    def build_graph(self, lambda_lattice):
        """
        Builds the graph based on a given LambdaLattice.
        
        Parameters:
            lambda_lattice (LambdaLattice): The LambdaLattice object to build the graph from.
        """
        # Add nodes and edges here
        for n, extent in enumerate(lambda_lattice.layers):
            for tau_value in extent.tau_values:
                self.add_node(n, tau_value) # add all nodes first
        for n, extent in enumerate(lambda_lattice.layers): 
            for tau_value in extent.tau_values:
                self.add_edges(n, tau_value, lambda_lattice) # add edges second so positions of nodes is known.
                
                
    def add_node(self, n_value, tau_value):
        """
        Adds a node to the graph and calculates its position based on n_value and tau_value.
        
        Parameters:
            n_value (int): The n-value for this node.
            tau_value (int): The tau-value for this node.
        """
        node = (n_value, tau_value)
        node_pos = self.calc_node_position(n_value, tau_value)
        self.graph.add_node(node, n_value=n_value, tau_value=tau_value, pos=node_pos)
    

    def add_edges(self, n_value, tau_value):
        """
        Adds edges from the given node to its transition and cyclic nodes and calculates edge curvature.
        
        Parameters:
            n_value (int): The n-value (lambda layer) of the node.
            tau_value (int): The tau_value of the node in that lambda layer.
        """
        node = (n_value, tau_value)
        node_pos = self.graph.nodes[node]['pos']
        
        # Add the lambda transition edge (to the next layer)
        next_layer_node, collatz_like = self.lambda_transition_transform(n_value, tau_value)
        next_layer_node_pos = self.graph.nodes[next_layer_node]['pos']
        
        color = EDGE_COLOR['Transition-Collatz'] if collatz_like else EDGE_COLOR['Transition-NonCollatz']
        edge_type = 'Transition-Collatz' if collatz_like else 'Transition-NonCollatz'
        curvature = self.calc_curvature(node_pos, next_layer_node_pos)
        
        self.graph.add_edge(node, next_layer_node, color=color, type=edge_type, curvature=curvature)
        
        # Add the lambda cyclic edge (within the same layer)
        cyclic_node, collatz_like = self.lambda_cyclic_transform(n_value, tau_value)
        cyclic_node_pos = self.graph.nodes[cyclic_node]['pos']
        
        color = EDGE_COLOR['Cyclic-Collatz'] if collatz_like else EDGE_COLOR['Cyclic-NonCollatz']
        edge_type = 'Cyclic-Collatz' if collatz_like else 'Cyclic-NonCollatz'
        curvature = self.calc_curvature(node_pos, cyclic_node_pos)
        
        self.graph.add_edge(node, cyclic_node, color=color, type=edge_type, curvature=curvature)

        
    def calc_curvature(self, pos1, pos2, K=1):
        """
        Calculate the curvature between two nodes.
    
        Parameters:
            pos1 (tuple): Position tuple (x, y) of the first node.
            pos2 (tuple): Position tuple (x, y) of the second node.
            K (float): Curvature constant.
        
        Returns:
            A float representing the curvature. 0 for straight lines.
        """
        x1, y1 = pos1
        x2, y2 = pos2
        
        if x1 == x2:  # in the same lambda layer
            cyc_dist = abs(y1 - y2)
            dx = LAMBDA_LAYER_SEPARATION
            rad = dx / (K * cyc_dist)
            return rad
        else:
            return 0  # Transition edges should be straight
            

    def calc_node_position(self, n_value, tau_value):
        """
        Calculate the position of a node in the graph layout.
        
        Parameters:
            n_value (int): The n-value (lambda layer) of the node.
            tau_value (int): The tau-value of the node in that lambda layer.
            
        Returns:
            A tuple containing the x, y coordinates of the node.
        """
        x = n_value * LAMBDA_LAYER_SEPARATION
        y = tau_value * TAU_SEPARATION
        return (x, y)
    
    def show_graph(self, window_size=(10, 10), node_size=300, font_size=12, curvK=0.2):
        """
        Visualizes the graph using matplotlib.
        
        Parameters:
            window_size (tuple): Tuple containing width and height for the plot window.
            node_size (int): The size of each node.
            font_size (int): Font size for labels.
            curvK (float): Constant to control the curvature of edges.
        """
        
        # Create a figure and axis with specified window size
        plt.figure(figsize=window_size)
        
        # Extract positions and color mapping
        pos = nx.get_node_attributes(self.graph, 'pos')
        edge_colors = [self.graph[u][v]['color'] for u, v in self.graph.edges]
        
        # Draw nodes and labels
        nx.draw_networkx_nodes(self.graph, pos, node_color='skyblue', node_size=node_size)
        nx.draw_networkx_labels(self.graph, pos, font_size=font_size)
        
        # Draw edges individually to set curvature
        for u, v in self.graph.edges():
            edge_color = self.graph[u][v]['color']
            curvature = self.calc_curvature(pos[u], pos[v], curvK)
            
            # Only apply curvature to cyclic edges
            if self.graph[u][v]['type'].startswith('Cyclic'):
                nx.draw_networkx_edges(self.graph, pos, 
                                        edgelist=[(u, v)], 
                                        edge_color=edge_color, 
                                        connectionstyle=f'arc3,rad={curvature}')
            else:  # For transition edges, draw them as straight lines
                nx.draw_networkx_edges(self.graph, pos, 
                                        edgelist=[(u, v)], 
                                        edge_color=edge_color)
        
        # Show the plot
        plt.show()
    
    
    def register_click_event(self):
        """Register click events on the graph."""
        pass
        

class LambdaLattice:
    def __init__(self):
        """Initialize the LambdaLattice."""
        self.layers = []  # List of layers, each layer is a list of LambdaExtents
        self.nodes = {}  # Nodes organized by their n-value and Tau values
        self.start_n = None  # Start n-value
        self.end_n = None  # End n-value

    @staticmethod
    def lambda_transition_transform(n_value, tau_value):
        """Calculate the lambda transition transform.
                also returns a flag which indicates if the transition if collatz-like
        """
        if even(tau_value): # even tau_value
            return (n_value + 1, (3 * tau_value + 3 * 3 ** n_value + 1) // 2), False
        else:  # odd tau_value
            return (n_value + 1, (3 * tau_value + 1) // 2), True # collatz-like
    
    @staticmethod
    def lambda_cyclic_transform(n_value, tau_value):
        """Calculate the lambda cyclic transform."""
        if even(tau_value):  # even tau_value
            return (n_value, tau_value // 2), True # collatz-like
        else:  # odd tau_value
            return (n_value, (3 ** n_value + tau_value) // 2), False
        
    def add_extent(self, extent):
        """Add a LambdaExtent to the lattice."""
        n = extent.n_value  
        tau_values = extent.tau_values
        
        # Update start and end n-values
        self.start_n = min(self.start_n, n) if self.start_n is not None else n
        self.end_n = max(self.end_n, n) if self.end_n is not None else n

        # Add nodes
        self.nodes[n] = tau_values

        # Add the extent to the layers
        self.add_layer(extent)
    
    def add_layer(self, extent):
        """Add a new lambda layer based on a given extent."""
        self.layers.append(extent)
    
    def find_extent(self, value):
        """Find the extent containing a given value."""
        pass
        

class LambdaExtent:
    def __init__(self, n_value, start_value, end_value):
        """
        Initialize a LambdaExtent.
        
        Parameters:
            n_value (int): The n-value for this extent.
            start_value (int): The start of the Tau-value range for this extent.
            end_value (int): The end of the Tau-value range for this extent.
        """
        self.n_value = n_value
        self.start_value = start_value
        self.end_value = end_value

    @property
    def tau_values(self):
        """
        Generate the Tau values for this extent, avoiding multiples of 3.
        
        Returns:
            List[int]: The Tau values within the extent.
        """
        return [x for x in range(self.start_value, self.end_value + 1) if mod3(x) != 0]
        
    
    def contains(self, value):
        """Check if a value is within the extent."""
        pass
        