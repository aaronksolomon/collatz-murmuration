#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Aug 16 18:40:18 2023

@author: phapman
"""

from anytree import RenderTree
from anytree import Node
from anytree import AsciiStyle, ContStyle
import networkx as nx
import matplotlib.pyplot as plt
import math as mt
from collatz.coset import _Coset as Coset #stub, this class is not used below.

#from anytree.iterators import PreOrderIter
#this code is depricated and no longer works in v2.0 to regain functionality, new PowerCoset class would need to be factored in.

class ABnode(Node):
    def __init__(self, coset, parent=None, children=None):
        """
        Initializes an ABnode with a given coset (a, b).

        :param coset: Instance of the Coset class
        :param parent: Parent node (optional)
        :param children: List of child nodes (optional)
        """
        super().__init__(coset, parent=parent, children=children)
        self.coset = coset

    def __str__(self):
        """
        Returns a string representation of the node.

        :return: str
        """
        return f"({self.coset.m}, {self.coset.a})"
    
    @property
    def coset_pair(self):
        return self.coset.pair


class ABtree:
    def __init__(self, coset, depth):
        """
        Initializes an ABtree with a given coset (a, b) and maximum depth.

        :param coset: Instance of the Coset class
        :param depth: Maximum depth of the tree
        """
        self.root = ABnode(coset)
        self.depth = depth
        self.size = 1  # Initializing the size with the root node
        self._build_tree(self.root, 0)

    def _build_tree(self, node, current_depth):
        """
        Recursively builds the tree based on the coset transformations.

        :param node: Current node
        :param current_depth: Current depth of recursion
        """
        if current_depth >= self.depth:
            return

        coset = node.coset
        # Apply transformations
        if coset.is_L0():
            transformed_coset = coset.collatz_transform()
            child = ABnode(transformed_coset, parent=node)
            self.size += 1  # Incrementing size for one child
            self._build_tree(child, current_depth + 1)
        else:  # Splitting case
            z1_coset, z2_coset = coset.split_transform()
            z1_child = ABnode(z1_coset, parent=node)
            z2_child = ABnode(z2_coset, parent=node)
            self.size += 2  # Incrementing size for two children
            self._build_tree(z1_child, current_depth + 1)
            self._build_tree(z2_child, current_depth + 1)

        
    def show(self, highlight=None, ascii=False):
        """
        Print the tree in a textual format, optionally highlighting specific nodes.
    
        :param highlight: A list of (a, b) pairs to highlight. Default is None.
        """
        if highlight is None:
            highlight = []
    
        style = AsciiStyle() if ascii else ContStyle()
        
        for pre, fill, node in RenderTree(self.root, style=style):
            highlight_str = "*" if node.coset_pair in highlight else ""
            print(f"{pre}{node} {highlight_str}")

class ABgraph:
    
    CYC_EDGE_COLOR = 'blue'
    CYC_NODE_COLOR = 'skyblue'
    TX_EDGE_COLOR = 'red'
    TX_NODE_COLOR = 'red'
    DEFAULT_NODE_COLOR = 'white'
    LAMBDA_LAYER_SEPARATION = 5
    
    def __init__(self, n_min, n_max):
        """
        Initializes the ABgraph object and builds the graph with n lambda layers.
        
        :param start_coset: an instance of the Coset class
        :param n: number of iterations
        """
        self.G = nx.DiGraph()
        self.n_min = n_min
        self.n_max = n_max
        self.build_graph(self.n_min, n_max)

    def build_graph(self, n_min, n_max, l_type='single'):
        """Recursively builds the graph. n is the number of lambda levels 
            to build. 
        """
        
        def build_lambda_layer1(n, n_max):
            """ 
            build lambda layer with only a. = 3^n nodes using lambda_cyclic and lambda_transition transforms.
            """
            a0 = 3**n
            b0 = 1
            p = Coset(a0, b0)
            layer_size = len(p.tau_list) # only elements from Tau1
            
            for i in range(layer_size):
                p_transition = p.lambda_transition_transform()
                p_cyclic = p.lambda_cyclic_transform()
                
                self.G.add_edge(p.pair, 
                                p_cyclic.pair, 
                                transform="Lcyc",
                                edge_color=self.CYC_EDGE_COLOR)
                if n < n_max: #only add transition edge to next layer if we aren't in last layer.
                    self.G.add_edge(p.pair, 
                                    p_transition.pair, 
                                    transform="Ltrans", 
                                    edge_color=self.TX_EDGE_COLOR)
                    
                self.G.nodes[p.pair]['node_color'] = self.DEFAULT_NODE_COLOR
                
                p = p_cyclic
                
            
        def build_lambda_layer2(n, n_max):
            """
            build the lambda layer for the given n, start value (a, b) = (3^n, 1)
            use double symmetry with both a = 3^n and a = 2*3^n layers.
            """
            
            a0 = 3**n
            b0 = 1
            p = Coset(a0, b0)
            cycle_len = 2 * 2 * a0 // 3 # 2/3 of elements in range 3^n are not multiples of three. 
                                        # must doube to get all elements from Tau1 and Tau2.

            for i in range(cycle_len): 
                (a, b) = p.pair
                a_p, b_p = parity2(a, b)
                
                # Apply transformation based on parity
                if (a_p, b_p) == (0, 0):  
                    p_cyc = p.collatz_transform()
                    self.G.add_edge(p.pair, p_cyc.pair, transform='Cz', edge_color=self.CYC_EDGE_COLOR)
                    self.G.nodes[p.pair]['node_color'] = self.CYC_NODE_COLOR
                    
                elif (a_p,b_p) == (0, 1):
                    p_cyc = p.split_Sn()
                    p_coll = p.collatz_transform()
                    self.G.add_edge(p.pair, p_cyc.pair, transform='Sn', edge_color=self.CYC_EDGE_COLOR)
                    self.G.nodes[p.pair]['node_color'] = self.CYC_NODE_COLOR
                    if n < n_max:	# only add lambda transitions if building next layer
                        self.G.add_edge(p.pair, p_coll.pair, transform='Cz', edge_color=self.TX_EDGE_COLOR)
                        
                elif (a_p, b_p) == (1, 0):
                    p_cyc = p.split_Sn()
                    p_non_cyc = p.split_Sr()
                    p_coll = p_non_cyc.collatz_transform()
                    self.G.add_edge(p.pair, p_cyc.pair, transform='Sn', edge_color=self.CYC_EDGE_COLOR)
                    self.G.nodes[p.pair]['node_color'] = self.CYC_NODE_COLOR
                    # also add non cyclic coset and following collatz coset
                    self.G.add_edge(p.pair, p_non_cyc.pair, transform='Sr', edge_color=self.TX_EDGE_COLOR)
                    self.G.nodes[p_non_cyc.pair]['node_color'] = self.TX_NODE_COLOR
                    if n < n_max:
                        self.G.add_edge(p_non_cyc.pair, p_coll.pair, transform='Cz', edge_color=self.TX_EDGE_COLOR)
                        
                elif (a_p, b_p) == (1, 1):
                    p_cyc = p.split_Sr()
                    p_non_cyc = p.split_Sn()
                    p_coll = p_non_cyc.collatz_transform()
                    self.G.add_edge(p.pair, p_cyc.pair, transform='Sr', edge_color=self.CYC_EDGE_COLOR)
                    self.G.nodes[p.pair]['node_color'] = self.CYC_NODE_COLOR
                    # also add non cyclic coset and following collatz coset
                    self.G.add_edge(p.pair, p_non_cyc.pair, transform='Sr', edge_color=self.TX_EDGE_COLOR)
                    self.G.nodes[p_non_cyc.pair]['node_color'] = self.TX_NODE_COLOR
                    if n < n_max:
                        self.G.add_edge(p_non_cyc.pair, p_coll.pair, transform='Cz', edge_color=self.TX_EDGE_COLOR)
                        
                p = p_cyc 	# we want to follow the cyclic branch first to
                                # fill out the full lambda layer		
        if l_type == 'single':
            for current_n in range(n_max, n_min - 1, -1):
                build_lambda_layer1(current_n, n_max)
        else:
            for current_n in range(n_max, n_min - 1, -1):
                build_lambda_layer2(current_n, n_max)
            
    
    def calc_lambda_layered_positions(self):
        """
        Calculate the positions of nodes for graph plotting in a specialized layout.
        
        Args:
            nodes (list of tuple): List of nodes, each represented as (a, b).
            
        Returns:
            dict: Dictionary containing positions for each node.
        """
        
        nodes = list(self.G.nodes)
        
        # Sort nodes by 'a' values to separate them into lambda layers
        nodes.sort(key=lambda x: x[0]+x[1])
        
        # Initialize variables to hold the result and intermediate calculations
        positions = {}
        x_coord = 0
        prev_n = None
        
        # Initialize y_offset for vertical placement within each lambda layer
        y_offset = {}
        
        for a, b in nodes:
            # Calculate which lambda layer this node belongs to
            n = int(mt.log(abs(a), 3))
            
            # Check if this is a new lambda layer
            if n != prev_n:
                x_coord += self.LAMBDA_LAYER_SEPARATION  # Move out for a new lambda layer
                y_offset = {}  # Reset y_offset for the new layer
            else:
                if a not in y_offset:
                    x_coord += self.LAMBDA_LAYER_SEPARATION  
            
            # Increment the y_offset for nodes with the same 'a' value
            y_offset[a] = y_offset.get(a, 0) + 1
            
            # Store the position (x_coord is the x-coordinate, y_offset[a] is the y-coordinate)
            positions[(a, b)] = (x_coord, y_offset[a])
            
            prev_n = n
        
        return positions

# Test with a simplified list of nodes
#positions = calculate_positions(nodes)
#print(positions)
    def show(self, 
            pos=None, 
            node_size=0, 
            scale=1, 
            font=12, 
            curvK=1, 
            plot_x_dim=10, 
            plot_y_dim=10):
        """
        Draw the graph using NetworkX and Matplotlib.

        Parameters:
        - pos: A dictionary of node positions (optional) default is spiral layout.
        - size: node size (optional). default is 100
        - scale: graph scaling (optional). default is 1.
        - font: display font size (optional). default is 10
        
        
        """
        
        plt.figure(figsize=(plot_x_dim, plot_y_dim))  # Set the figure size; you can change the dimensions as needed

        # Uncomment the following lines if needed
        # n = nx.number_of_nodes(self.G)
        # k = 8 * (1 / mt.sqrt(n))

        if pos == 'spiral':
            pos = nx.spiral_layout(self.G, scale=scale, equidistant=True)
        else:
            pos = self.calc_lambda_layered_positions()
            
        # Extract edge colors
        edge_colors = [self.G[u][v]['edge_color'] for u, v in self.G.edges()]

        # Extract node colors
        node_colors = [self.G.nodes[n].get('node_color', 'white') for n in self.G.nodes()]

        # Plot nodes and labels
        nx.draw_networkx_nodes(self.G, pos, node_color=node_colors, node_size=node_size)
        nx.draw_networkx_labels(self.G, pos, font_size=font, font_color='white')

        # Plot edges individually to set connectionstyle
        for u, v in self.G.edges():
            edge_color = self.G[u][v].get('edge_color', 'white')
            curvature = self.calc_curvature(pos[u], pos[v], curvK)
            nx.draw_networkx_edges(self.G, pos, 
                                    edgelist=[(u, v)], 
                                    edge_color=edge_color,
                                    connectionstyle=f'arc3,rad={curvature}')
                           
        plt.show()

    def calc_curvature(self, pos1, pos2, K):
                x1 = pos1[0]
                x2 = pos2[0]
                y1 = pos1[1]
                y2 = pos2[1]
                if x1 == x2:  #in same lambda layer
                    cyc_dist = abs(y1 - y2)
                    dx = self.LAMBDA_LAYER_SEPARATION
                    rad = dx / (K * cyc_dist)
                    return rad
                else:
                    return 0
                
    def show_cycles(self):
        cycles = list(nx.simple_cycles(self.G))
        
        for i, cycle in enumerate(cycles):
            cycle_graph = self.G.subgraph(cycle)
            pos = nx.spiral_layout(cycle_graph, scale = 5, equidistant=True)
            plt.figure(figsize=(10, 10))
            nx.draw(cycle_graph, pos,
                    with_labels=True, 
                    node_color="orange", 
                    font_size=7, 
                    node_size=50)
            plt.title(f"Cycle {i+1}")
            plt.show()
            
# Sample run
#start_coset = Coset(3, 5)
#graph = ABGraph(start_coset, 5)
#graph.draw()
    
