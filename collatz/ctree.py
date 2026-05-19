#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sat Jul 22 09:45:44 2023
Ctree is a class of trees based on anytree to explore collatz trees
@author: phapman
"""

from anytree import Node, RenderTree, ContStyle, PreOrderIter, PostOrderIter, LevelOrderIter, LevelOrderGroupIter, ZigZagGroupIter
from collatz.colorint import ColInt
from collatz.coll_utils import wait
from collatz.math_utils import tri, even, odd
from collatz.coll_functions import inv_collatz_map


def _rich_style():
    try:
        from rich.style import Style
    except ImportError as exc:
        raise ImportError("Ctree.show requires optional dependency 'rich'.") from exc
    return Style


def _ipython_display():
    try:
        from IPython.display import HTML, display
    except ImportError as exc:
        raise ImportError("Ctree.show requires optional dependency 'IPython'.") from exc
    return display, HTML


class DuplicateNodeError(Exception):
    """Exception raised when a duplicate node value is attempted to be created in the Ctree.

    Attributes:
        node_value (int): The duplicate node value that caused the exception.
    """
    def __init__(self, node_value):
        message = f"Node with value '{node_value}' already exists. Duplicate node values are not allowed."
        super().__init__(message)

class ParentNotFoundError(Exception):
    """Exception raised when a parent node with a specific value is not found in the Ctree.

    Attributes:
        node_value (int): The value of the parent node that is not found.
    """
    def __init__(self, node_value):
        message = f"Parent node with value '{node_value}' not found."
        super().__init__(message)

class DuplicateRootError(Exception):
    """Exception raised when attempting to create a root node with no parent when the root node already exists."""
    def __init__(self):
        message = "Attempt to create root node with no parent. Root node already exists."
        super().__init__(message)

class Cnode(Node):
    """Custom Node class for Ctree that represents a node in the Collatz tree.

    Attributes:
        val (int): The value associated with the node.
        parent (Cnode): The parent node of this node.
        depth (int): The depth of the node in the tree.
        also inherits API of Node class defined in Anytree module.
        See online documentation for other properties and API of Node class.
    """
    def __init__(self, val, parent=None, depth=None):
        #if not isinstance(val, int):
        #    raise TypeError("Node values must be of type int")

        super().__init__(val, parent=parent)

    @property
    def val(self):
        """Get the value of the node."""
        return self.name

    @property
    def color(self):
        """Get the color of the node based on its value."""
        return ColInt.color(self.val) if isinstance(self.val, int) else None

    def iscolor(self, color):
        """Check if the node's value represents the specified color.

        Args:
            color (int): The color to check against.

        Returns:
            bool: True if the node's value represents the specified color, False otherwise.
        """
        return ColInt.iscolor(self.val, color) if isinstance(self.val, int) else None
    
    def add_child(self, child_node):
        """Adds a child node to this node.
    
        Args:
            child_node (Cnode): The child node to add.
    
        Returns:
            CNode: The child node that was added.
    
        Raises:
            TypeError: If the child_node is not of the correct type.
        """
        # Ensure that the child_node is the correct type or raise an error
        if not isinstance(child_node, Cnode):
            raise TypeError("Child node must be of type Cnode")
    
        # Set the parent of the child_node to this instance
        child_node.parent = self
    
        return child_node  # Optionally return the child node for further operations


class Ctree():
    """Custom Collatz Tree class that represents the Collatz tree data structure.

    Attributes:
        _DEFAULT_DEPTH (int): The default maximum depth of the tree.
        _MAXLINE (int): The maximum line length used for rendering the tree.
        _default_test (function): A null test filter function used for tree construction.
                This function returns True for all nodes.
        root (Cnode): The root node of the tree.
        _nodes (dict): A dictionary containing all nodes in the tree, indexed by their values.
    """
    _DEFAULT_DEPTH = 10
    _MAXLINE = 200
    _default_test = lambda self, x: True

    def __init__(self, *args, **kwargs):
        """Initialize the Collatz Tree.

        The tree is constructed based on the given arguments.

        Args:
            *args: Variable length argument list.
                - args[0] (int): The value of the root node.
                - args[1] (int, optional): The maximum depth of the tree (default is 10).
                - args[2] (function, optional): The filter used to filter values to be added to the tree.
                - args[3] (function, optional): The inverse Collatz map function (default is standard 3x+1 map).

            **kwargs: Keyword arguments.
                - depth (int): The maximum depth of the tree (overrides the second argument from *args).
                - _filter (function): The filter used to filter values to be added to the tree (overrides the third argument from *args).
                - inverse_collatz_map (function): A custom inverse Collatz map function (overrides the fourth argument from *args).

        Raises:
            TypeError: If the root node value is not an integer.
        """
        self.root = None
        self._nodes = {}
        self._min = float('inf')
        self._max = float('-inf')
        self._default_inverse_map = inv_collatz_map(3, 1)
        max_depth = 0
        _filter = self._default_test
        m, k = kwargs.get('mk_pair', (3, 1))

        if args:
            root_val = args[0]

            if len(args) > 1:
                max_depth = args[1]

            if len(args) > 2:
                _filter = args[2]

            if len(args) > 3:
                m, k = args[3]  # this should be the m, k pair

            if 'depth' in kwargs:
                max_depth = kwargs['depth']

            if '_filter' in kwargs:
                _filter = kwargs['_filter']

            if 'mk_pair' in kwargs:
                m, k  = kwargs['mk_pair']

            if _filter is None:
                _filter = self._default_test

            if max_depth == 0:
                max_depth = self._DEFAULT_DEPTH

            self._buildtree(root_val, max_depth, _filter, m, k)

    def __getitem__(self, val):
        """Get the Cnode object with the given value using the index operator.

        Args:
            val (int): The value of the node to retrieve.

        Returns:
            Cnode: The Cnode object with the given value.

        Raises:
            KeyError: If the node with the specified value does not exist in the tree.
        """
        try:
            return self._nodes[val]
        except KeyError:
            raise KeyError(f"Node '{val}' is not in the tree")

    def __contains__(self, x):
        """Check if a node with the specified value or Cnode object exists in the tree.

        Args:
            x (int or Cnode): The value or Cnode object to check.

        Returns:
            bool: True if the value or Cnode object exists in the tree, False otherwise.
        """
        if isinstance(x, int):
            return x in self._nodes
        
        elif isinstance(x, Cnode):
            return x in self._nodes.values()
        
        else:
            return False
        
    def __iter__(self):
        return PreOrderIter(self.root)

    @property
    def size(self):
        """Get the number of nodes in the tree.

        Returns:
            int: The number of nodes in the tree.
        """
        return len(self._nodes)
    
    @property
    def rootval(self):
        """
        What is value of root node.
        
        Returns 
            int: The value of the root node of the tree.
        

        """
        return self.root.val

    @property
    def children(self):
        return self.root.children    
    
    @property
    def leaves(self, nodes=False):
        
        leaves = self.root.leaves
        if nodes:
            return leaves
        
        return [node.val for node in leaves]
    
    @property
    def max(self):
        return self._max
    
    @property
    def min(self):
        return self._min
    
    def _create_node(self, val, parentval=None):
        """Create a new node in the tree with the given value and parent.

        Args:
            val (int): The value of the new node.
            parentval (int, optional): The value or Cnode object of the parent node.
                If None (default), the new node is considered as the root.

        Returns:
            Cnode: The newly created node.

        Raises:
            DuplicateNodeError: If a node with the same value already exists in the tree.
            ParentNotFoundError: If the specified parent node does not exist in the tree.
            DuplicateRootError: If attempting to create a root node with no parent when the root node already exists.
        """
        #if not isinstance(val, int):
        #    raise ValueError(f"int expected. {val} received.")
        # allowing not integer values to be special -- a character for loops.
            
        if val in self._nodes:
            raise DuplicateNodeError(val)
        

        if parentval is None:
            
            if self.root is None:
                self.root = Cnode(val)
                self._min = val
                self._max = val
                self._nodes[val] = self.root
                
            else:
                raise DuplicateRootError()
                
            return self.root

        elif parentval not in self._nodes:
            raise ParentNotFoundError(parentval)

        else:
            newnode = Cnode(val, parent=self._nodes[parentval])
            self._nodes[val] = newnode
            
            # Update min and max values
            if isinstance(val, int):
                if val < self._min:
                    self._min = val
                if val > self._max:
                    self._max = val


            return newnode
        
    
    def _buildtree(self, x, n, _filter, m, k):
        """Build a Collatz tree starting at a given value x and following the specified filter.

        The tree always starts at x, even if x does not pass the filter.

        Args:
            x (int): The starting value for the tree.
            n (int): The maximum depth of the tree.
            _filter (function): The filter function used to filter values to be added to the tree.
        """
        inverse_map = inv_collatz_map(m, k)
        stack = [(x, n, None)]

        while stack:
            x, n, parentval = stack.pop()

            # temporary node to use with the filter since all tests operate on nodes.
            x_node = Cnode(x)

            if parentval and not _filter(x_node):
                # don't add any values after this node 
                # if it is not the root and does not meet the filter
                continue

            # handle duplicate node (cycle) here
            if x in self._nodes:
                print(f"cycle detected at: {x}")
                self._create_node(f"c{x}", parentval)
                continue # don't add this terminating value to the stack.

            if not parentval or _filter(x_node):
                # always create the root node if no parent
                # or create nodes that pass the filter
                self._create_node(x, parentval)

            if n > 1:
                if x % m != 0:  # can ignore multiples of m, as these will never branch (assuming k not zero)
                    branch1, branch2 = inverse_map(x)
                    if branch2:
                        stack.append((branch2, n - 1, x))
                    stack.append((branch1, n - 1, x))
                # if not tri(x):
                #     if tri(2 * x - 1):
                #         # This is the case where we have a branch
                #         # 2x-1 is a multiple of three.
                #         stack.append(((2 * x - 1) // 3, n - 1, x))
                #     stack.append((2 * x, n - 1, x))  # put even value on second so it pops first
                     
    def subtree(self, *args, **kwargs):
        """Build a new subtree from the original tree starting on a specified value, meeting a filter.

        The subtree is created starting at the specified value, and all descendant nodes that meet the specified
        filter are included in the new subtree. The 'cut' parameter allows for the choice to either include all
        children of nodes that meet the filter or to exclude children whose parent does not meet the filter.

        Args:
            *args: Variable length argument list.
                - args[0] (int, optional): The value of the node where the subtree starts. If not provided, starts at the root node.

            **kwargs: Keyword arguments.
                - _filter (function, optional): The filter function used to filter values to be added to the subtree.
                - cut (bool, optional): If True, excludes children of nodes that do not meet the filter (default is False).

        Returns:
            Ctree: A new Ctree object representing the subtree.

        Raises:
            KeyError: If the specified starting value for the subtree does not exist in the original tree.
        """
        
        start_val = args[0] if args else self.root.val
        _filter = kwargs.get('_filter', self._default_test)
        if _filter is None:
            _filter = self._default_test
        cut = kwargs.get('cut', False)


        start_node = self[start_val]

        newtree = Ctree()
        root = newtree._create_node(start_val, None)

        for current_node in PreOrderIter(start_node):
            parent = current_node.parent

            if _filter(current_node) and current_node.val != start_val:

                # if we are cutting off subtrees whose parents don't match filter:
                if cut:

                    if parent and _filter(parent):
                        newtree._create_node(current_node.val, parent.val)

                else:
                    # if not cutting all subtrees, find the last parent matching filter:
                    # important to note that we are searching in the original tree,
                    # that is using self.find_parent(...)
                    orig_parent = self.find_parent(current_node.val, _filter)

                    if orig_parent and orig_parent.val in newtree:
                        newtree._create_node(current_node.val, orig_parent.val)
                        
                    else:
                        # use the root if the parent is not in newtree, or there is
                        # no parent that satisfies filter
                        newtree._create_node(current_node.val, root.val)

        return newtree
    

    def traverse(self, iterator=PreOrderIter, _filter=None, nodes=False, stop=None, maxlevel=None):
        """
        Traverse the tree using the specified iterator and return the traversal as a list.

        Parameters:
            iterator (iter): An iterator from anytree library (e.g., PreOrderIter, PostOrderIter, etc.).
                            Default is PreOrderIter
            filter (function): A function that takes a node and returns a boolean indicating
                             whether the node should be included in the traversal list.
                             Default is None (no filtering based on filter).
            nodes (bool or Type[Tree]): If False, values of nodes visited during traversal are returned.
                                   If True or a type from anytree, actual nodes are returned.
                                   Default is False.
            stop (function): Stop iteration if stop function applied to node returns True
            maxlevel (int): maximum depth level in tree to traverse to

        Returns:
            list: A list containing the values or nodes of visited nodes during traversal.
        """
        
        valid_iterators = [PreOrderIter, PostOrderIter, LevelOrderIter, LevelOrderGroupIter, ZigZagGroupIter]
        
        if iterator not in valid_iterators:
            raise ValueError(f"Invalid iterator. Valid values are {valid_iterators}.")

        traversal = iterator(self.root, filter_=_filter, stop=stop, maxlevel=maxlevel)

        node_list = traversal
          
        if nodes:
            return node_list

        # otherwise, if node flag not set (default), return a list of values:
        return [node.val for node in node_list]
    
    
    def prune(self, value, keep_parent=True):
        """
        Prune the tree to the subtree starting at the specified node value.
    
        Parameters
        ----------
        value : int
            The value of the new root node.
        keep_parent : bool, optional
            Whether to keep the parent of the new root node and its other children but not their subtrees.
            Default is False.
    
        Raises
        ------
        ValueError:
            If the value does not exist in the tree.
        """
        # Check if the value exists in the tree
        if value not in self._nodes:
            raise ValueError(f"Value {value} does not exist in the tree.")
    
        # Find the new root
        new_root = self._nodes[value]
    
        if keep_parent and new_root.parent:
            parent = new_root.parent
    
            # Detach subtrees of siblings of the new root
            for sibling in parent.children:
                if sibling != new_root:
                    sibling.children = []
    
            # Update the root to the parent of the new root
            self.root = parent
            self.root.parent = None
        else:
            # Detach parents and siblings
            new_root.parent = None
            self.root = new_root
    
        # Update the _nodes dictionary
        new_nodes = {}
        for node in PreOrderIter(self.root):
            new_nodes[node.val] = node
        self._nodes = new_nodes
    
        # Update the min and max
        self._min = min(new_nodes.keys())
        self._max = max(new_nodes.keys())
        


    def expand(self, val, depth, _filter=None):
        """
        Expands a specific node within the tree, preserving its current children and adding new children.
    
        Args:
            val (int): The value of the node that needs to be expanded.
            depth (int): The depth to which the expansion should be done.
            _filter (function, optional): A filter function to limit the expansion.
    
        Note:
            This function assumes the presence of methods like `find_node`, `subtree`, and `add_child` in the implementation.
            Make sure that the depth and filtering conditions are consistent with your original tree and the way you want to expand it.
        """
        
        # Find the node in the original tree that we want to expand
        target_node = self[val]
            
        # Create a new tree starting from the target value with the specified depth
        new_tree = Ctree(val, depth)
    
        # Extract the subtree from the new tree using the specified filter
        subtree_to_add = new_tree.subtree(_filter=_filter)
    
        # Merge the children of the subtree with the existing children of the target node
        for child in subtree_to_add.children:
            # Add only if the child doesn't already exist in the target node's children
            if not any(existing_child.val == child.val for existing_child in target_node.children):
                target_node.add_child(child)
    
   
    def find_parent(self, val, _filter):
        """Find the nearest parent of a node with the specified value, matching a given filter.

        Args:
            val (int): The value of the node whose parent should be found.
            filter (function): The filter function used to filter values to be matched for the parent.

        Returns:
            Cnode or None: The Cnode object representing the nearest parent node that matches the filter.
                           Returns None if no parent matching the filter is found.
        """
        if val in self:
            parent = self[val].parent
        else:
            return None

        while True:
            if parent is None:
                return None
            elif _filter(parent):
                return parent
            else:
                parent = parent.parent
  
                
    def child_list(self, val):
        """
        Parameters
        ----------
        val : int
            The value in the Ctree whose immediate children in the tree will be returned.

        Returns
        -------
        list
            Child_list(val) returns a list of values of all nodes that are 
            children of the node with value val in the associated Ctree.

        """
        return [node.val for node in self._nodes[val].children]
     
    def show(self, 
            colors=True,             
            max_depth=None, 
            delay=0, 
            highlight=None, 
            highlight_func=None, 
            augment_func=None,
            odd_even=False):
        """Pretty print the Collatz tree with colors, depth, and delay settings.

        Args:
            colors (bool, optional): If True (default), display the tree with colors based on node values.
            max_depth (int, optional): The maximum depth of the tree to display. Nodes deeper than max_depth will not be shown.
            delay (float, optional): The delay in seconds between displaying nodes.
            highlight (list, optional): A list of values that should be highlighted by reversing.
            highlight_func (function, optional): A function that takes a node as input and returns True if the node should be highlighted
                with underlining.
            augment_func: if given this function is called on each node as it is 
                encountered and the result is displayed in the tree following the node value.
            odd_even: if True, show odd and even pattern by highlighting evens
        """
        Style = _rich_style()
        display, HTML = _ipython_display()
        
        def convert_style_to_css(style):
            """Convert a style object to a CSS string."""
            css_styles = []
            if hasattr(style, 'color') and style.color:
                css_styles.append(f"color: {style.color[0]};")
            if hasattr(style, 'bgcolor') and style.bgcolor:
                css_styles.append(f"background-color: {style.bgcolor};")
            if hasattr(style, 'bold') and style.bold:
                css_styles.append("font-weight: bold;")
            if hasattr(style, 'underline') and style.underline:
                css_styles.append("text-decoration: underline;")
            return ' '.join(css_styles)

        def create_node_html(pre, info_text, style):
            """Generate the HTML for a single node."""
            css_style = convert_style_to_css(style)
            pre_replaced = pre.replace(' ', '&nbsp;')  # Preserve spaces in preformatted text
            return f"<pre style='display: inline;'>{pre_replaced}</pre><span style='{css_style}'>{info_text}</span>"

        def should_display(node):
            """Determine whether a node should be displayed based on the highlight settings."""
            if node.val == self.rootval:
                return True  # always display the root
            if highlight is None:
                return True  # display all nodes if there is no highlight
            return (node.val in highlight) or (node.parent and node.parent.val in highlight)

        # Accumulate HTML fragments for the entire tree
        html_fragments = []

        # Append a CSS block at the start for common styles
        html_fragments.append("""
        <style>
            pre { display: inline; font-family: monospace; }
            span { color: white; }
        </style>
        """)

        # Iterate through the tree rendering each node
        for pre, _, node in self.render():
            
            if not should_display(node):
                continue  # Skip nodes not in the highlight list

            val = node.val
            
            if max_depth and node.depth > max_depth:
                continue  # Skip nodes deeper than max_depth

            # Determine the style for this node
            if isinstance(val, int):
                color = ColInt.hex_color(val)
            
            if highlight_func and highlight_func(node):
                style = Style(underline=True)
            if highlight and val in highlight:
                style = Style(bold=True, bgcolor=color, color="#000000")
            elif odd_even:
                if isinstance(val, str):
                    val = 'c'
                elif even(val):
                    style = Style(bold=True, color="white")
                    val = 0
                else:
                    style = Style(color="#606060")
                    val = 1
            elif colors:
                style = Style(color=color)                
            else:
                style = Style(color="white")
            
            if highlight_func and highlight_func(node):
                style = Style.combine([style, Style(underline=True)])
            
            # Ensure long lines are truncated
            if len(pre) >= self._MAXLINE:
                pre = pre[:self._MAXLINE] + ".."
            
            # Augment the display text if needed
            if augment_func:
                info_text = f"{str(val)}: {augment_func(node)}"
            else:
                info_text = str(val)
            
            # Append the HTML of this node to the list
            html_fragments.append(create_node_html(pre, info_text, style))

            # Insert a line break after each node
            html_fragments.append("<br>")

        # Join all the HTML fragments and display the entire tree at once
        full_html = ''.join(html_fragments)
        display(HTML(full_html))                


    def render(self):   
        return RenderTree(self.root, style=ContStyle())

    
class Filter:
    @staticmethod
    def max(max_value):
        return lambda node: node.val <= max_value

    @staticmethod
    def color(colorlist):
        return lambda node: any(ColInt.iscolor(node.val, color) for color in colorlist)
    
    @staticmethod
    def odd():
        """Create a filter function that filters nodes with odd values.

        Returns:
            function: A filter function that takes a node as input and returns True if the node's value is odd.
        """
        return (lambda x: odd(x.val))

    
