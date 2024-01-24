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

#from anytree.iterators import PreOrderIter
from collatz.utilities import odd, even, parity, parity2
from collatz.functions import collatz_function


class Partition:
    def __init__(self, a, b):
        """
        Represents a partition (a, b) for mathematical analysis related to the Collatz problem.
        
        :param a: integer
        :param b: integer
        """
        self.a = a
        self.b = b

    def __str__(self):
        coeff = f"{self.a}" if self.a != 1 else ""
        coset = f"+{self.b}" if self.b != 0 else ""
        
        return f"{coeff}Z{coset}"
    
    def __contains__(self, x):
        """
        if x = an+b for some n then x is in this partition coset aZ + b
        """
        return x % self.a == self.b

    def __lt__(self, other):
        if self.a < other.a:
            return True
        elif self.a == other.a and self.b < other.b:
            return True
        else:
            return False

    def __eq__(self, other):
        return self.a == other.a and self.b == other.b


    def __add__(self, other):
        return Partition(self.a + other.a, self.b + other.b)

    def __sub__(self, other):
        return Partition(self.a - other.a, self.b - other.b)
                        
    @property
    def pair(self):
        return (self.a, self.b)
        
    @property
    def parity(self):
        return (parity(self.a), parity(self.b))
        
    @property
    def tau_list(self):
        assert(self.is_L1()) # tau sets only defined for a = parity 1.
        tau = []
        a = self.a
        b = self.b
        
        while(b not in tau):
            tau.append(b)
            if even(b):
                b = b // 2
            else:
                b = (a + b) // 2
        
        return tau
        
    @staticmethod
    def all_cosets(a):  # including the identity partition
        return [Partition(a, 0)] + [Partition(a, b) for b in range(1, a) if b % a != 0]

    def is_L0(self):
        """
        Checks if the partition parity is in P_{2, L0}, meaning a is even.
        This subgroup corresponds to {(0, 0), (0, 1)} in Z/2Z x Z/2Z.

        :return: bool
        """
        return even(self.a)

    def is_L1(self):
        """
        Checks if the partition parity is in P_{2, L1}, meaning a is odd.
        
        :return: bool
        """
        return odd(self.a)
        
    def q_index(self, x):
        """
        finds the quotient of x in (a, b), that is the q such x = a * q + b
        """
        if x not in self:
          raise ValueError(f"quotient not defined. {x} not in {self}")
        return x // self.a
        
    def eval(self, n): 
        """ 
        evaluate the partition at a given n value: returns an + b
        """
        return self.a * n + self.b 

    def split_Sn(self):
        """
        Transforms the partition according to the S0 function.
        S0(a, b) = (2a, b)

        :return: Partition
        """
        return Partition(2 * self.a, self.b)

    def split_Sr(self):
        """
        Transforms the partition according to the Sr function.
        Sr(a, b) = (2a, a + b)

        :return: Partition
        """
        return Partition(2 * self.a, self.a + self.b)
    
    def split_transform(self):
        """
        Splits the partition (a, b) into two new partitions following the transformation rules:
        - Sn(a, b) = (2a, b), corresponding to Zn
        - Sr(a, b) = (2a, a + b), corresponding to Zr
        
        This splitting is done when 'a' is odd, as there is no well-defined parity for Z(a, b). The partition
        is split into two new partitions, each with well-defined parity, using the Sn and Sr transformations.
        
        :return: A tuple of two new Partition instances representing the Sn and Sr transformations
        """
        # Check if a is odd or even
        if not self.is_L1():
            raise ValueError("Split transformation can only be applied to partitions with odd 'a' value.")

        # Applying Sn and Sr transformations
        sn_partition = self.split_Sn()
        sr_partition = self.split_Sr()
        
        return sn_partition, sr_partition

    def collatz_transform(self):
        """
        Applies the canonical transformation to the partition (a, b) following the rules:
        If a is even:
            - If b is even: (a // 2, b // 2)
            - If b is odd: (3a, 3b + 1)
        This is the canonical case because Z(a, b) has well-defined parity, and we can apply a Collatz-like
        operation on it. This transformation gives a Collatz equivalent transformation on partition (a, b).

        :return: A new Partition instance representing the transformed partition
        """
        # Check if a is odd or even
        if not self.is_L0():
            raise ValueError("Canonical transformation can only be applied to partitions with even 'a' value.")

        # Transformation rules based on parity of b
        if even(self.b):
            return Partition(self.a // 2, self.b // 2)
        else:
            return Partition(3 * self.a // 2, (3 * self.b + 1) // 2)  # updated this transform to use the coll2 format
            
    def lambda_transition_transform(self, alpha=3, beta=1):
        # this is the transform that transitions to the next higher lambda layer
        # alpha and beta allow exploration of functions other than traditional collatz,
        # but functions of the form f(x) = alpha * x + beta for x odd. (x/2 for x even remains)
        assert odd(self.a)
        if even(self.b):
            return Partition(alpha * self.a, (alpha * (self.a + self.b) + beta) // 2) # based on Sr split
        else:
            return Partition(alpha * self.a, (alpha * self.b + beta) // 2) # based on Sn split
            
    def lambda_cyclic_transform(self):
        """ 
        this is the transform that stays within the same lambda layer given by a and forms 
        the cycle at this layer. 
        """
        assert odd(self.a)
        if even(self.b):
            return Partition(self.a, self.b // 2) # based on Sn split
        else:
            return Partition(self.a, (self.a + self.b) // 2) # based on Sr split
    
    @staticmethod
    def sequence(x, a=3, alpha=3, beta=1, fixed_point=None, reset=True, cycle_count= 3, cyclics=True):
        """
        generate the partition sequence starting with x an element of a partion of the form:(a, _)
        
        if reset is true, then the partition sequence restarts with a partion of the form (a, _) 
        when the iterated quotient q reaches a fixed point, that is, when x = a*3^n * q + b for repeated
        q values. The default reset_layer is the (3,_) layer (with k = 1) however this can be set to other
        layers such as k = 2, k = 3
        
        
        if cyclics is true then the transformation within the cyclic layer are also recorded
        
        elements are add until C(x) reaches a cycle and then cycle_count additionional tuples
        
        returns a list of tuples of the form (a, b, q, x) where x = a * q + b and 
        and x is the collatz value. this is the partition sequence of x given a.
        
        """
        C = collatz_function(alpha, beta)
        
        q_last = None
        q = x // a
        b = x % a
        p = Partition(a, b)
      
        seq_list = []
        collatz_seq = []

        while(cycle_count > 0):
            seq_list.append((*p.pair, q, x))
            collatz_seq.append(x)
            p_transition = p.lambda_transition_transform(alpha=alpha, beta=beta)
            p_cyclic = p.lambda_cyclic_transform()
            x = C(x)
            if x in collatz_seq:
                cycle_count -= 1
            if x in p_transition:
                q_last = q
                q = p_transition.q_index(x)
                p = p_transition
            else: 
                assert(x in p_cyclic)
                q_last = q
                q = p_cyclic.q_index(x)
                p = p_cyclic
            if (reset and (q == fixed_point or q == q_last) and p.a > a):
                seq_list.append((*p.pair, q, x))
                q = x // a
                b = x % a
                p = Partition(a, b)
                
        return seq_list

class ABnode(Node):
    def __init__(self, partition, parent=None, children=None):
        """
        Initializes an ABnode with a given partition (a, b).

        :param partition: Instance of the Partition class
        :param parent: Parent node (optional)
        :param children: List of child nodes (optional)
        """
        super().__init__(partition, parent=parent, children=children)
        self.partition = partition

    def __str__(self):
        """
        Returns a string representation of the node.

        :return: str
        """
        return f"({self.partition.a}, {self.partition.b})"
    
    @property
    def partition_pair(self):
        return self.partition.pair


class ABtree:
    def __init__(self, partition, depth):
        """
        Initializes an ABtree with a given partition (a, b) and maximum depth.

        :param partition: Instance of the Partition class
        :param depth: Maximum depth of the tree
        """
        self.root = ABnode(partition)
        self.depth = depth
        self.size = 1  # Initializing the size with the root node
        self._build_tree(self.root, 0)

    def _build_tree(self, node, current_depth):
        """
        Recursively builds the tree based on the partition transformations.

        :param node: Current node
        :param current_depth: Current depth of recursion
        """
        if current_depth >= self.depth:
            return

        partition = node.partition
        # Apply transformations
        if partition.is_L0():
            transformed_partition = partition.collatz_transform()
            child = ABnode(transformed_partition, parent=node)
            self.size += 1  # Incrementing size for one child
            self._build_tree(child, current_depth + 1)
        else:  # Splitting case
            z1_partition, z2_partition = partition.split_transform()
            z1_child = ABnode(z1_partition, parent=node)
            z2_child = ABnode(z2_partition, parent=node)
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
            highlight_str = "*" if node.partition_pair in highlight else ""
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
        
        :param start_partition: an instance of the Partition class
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
            p = Partition(a0, b0)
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
            p = Partition(a0, b0)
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
                    # also add non cyclic partition and following collatz partition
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
                    # also add non cyclic partition and following collatz partition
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
#start_partition = Partition(3, 5)
#graph = ABGraph(start_partition, 5)
#graph.draw()
    
