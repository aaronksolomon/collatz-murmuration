#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sat Aug  5 07:23:09 2023

@author: phapman

explorations of Ctrees
"""
from collatz.ctree import Ctree
from collatz.utilities import odd, modx, log2, filtered_range, tri
from collatz.color import ColInt
#from collatz.display import highlight_display
from collatz.filter import Filter
from collatz.functions import collseq

#%% define filter functions:
    
mf10k   = Filter.max(10000)           
mf20k   = Filter.max(20000)
mf30k   = Filter.max(30000)
mf40k   = Filter.max(40000)     
mf100k  = Filter.max(100000)    
mf250k  = Filter.max(250000)
mf500k  = Filter.max(500000)
mf1m    = Filter.max(10e6)      


rgff = (
    lambda n: (
        ColInt.isdeepgreen(n.parent.val) 
        if (n.parent and ColInt.isredgreen(n.val))
        else False
    )
)

bgff = (
    lambda n: (
        ColInt.isdeepgreen(n.parent.val) 
        if (n.parent and ColInt.isbluegreen(n.val))
        else False
    )
)

ggff = (
    lambda n: (
        ColInt.isdeepgreen(n.parent.val) 
        if (n.parent and ColInt.isdeepgreen(n.val))
        else False
    )
)

nbff = ( 
    lambda n: (
        (odd(n.val))
        if (n.parent and ColInt.isgreen(n.parent.val))
        else False
    )
)

#%% supplemental highlight functions based on mod4
    
mod4 = modx(4)

mod4_aug = lambda node: mod4(node.val)

def comp_aug(x):
    return lambda node: f"{mod4(node.val)}, {node.val // x}, {log2(node.val / x)}"


#%% create t10, t20 and t30 trees and subtrees:

t10 = Ctree(8, 10)    
t20 = Ctree(8, 20)        
t30 = Ctree(8, 30)

#%% create some subtrees:
t30m10k = t30.subtree(criterion=mf10k)

t30m10k_nb = t30m10k.subtree(criterion=nbff)

t20_nb = t20.subtree(criterion=nbff)

t30_nb = t30.subtree(criterion=nbff)

#%% display t30 nonbranching subtree:
    
t30_nb.show(augment_func=mod4_aug)

#%% exploring an offshoot at a large value from t30:
    
tx46k = Ctree(464213, 30)

tx46k_nb = tx46k.subtree(criterion=nbff)

#%% a fairly large starting tree as a base:

btree = Ctree(8, 150, criterion=mf100k)

#%% exploring random start values of non-branching subtrees using btree as base:
    
ex_range = filtered_range(range(9, 1000, 2), tri)

ratios = []
mins = []
for r in ex_range: 
    ColInt.display(r)
    
    if not r in btree:
        print(f"*** {r} not in base tree. ***")
        continue
    
    nb = btree.subtree(r, criterion=nbff)
    #print(f"nb tree size: {nb.size}")
    
    cl = nb.child_list(r)
    #print(f"child list: {cl}")
    if cl:
        l = cl[-1] # last child 
        ratio = r / l
    else:
        print(f"*** {r} has no children in subtree. ***")
        ratio = 0

    #print(f"root/child {r}/{l}: {ratio}, div: {r // l}, rem: {r % l}")

    ratios += [(r, ratio)]
    nb_leaves = nb.leaves
    nb_leaves.sort()
    if nb_leaves[0] > r:
        print(f"smallest leaf = {nb_leaves[0]} greater than root. Ratio = {ratio}. Min = {nb.min}")
    
    if (ratio < 1) and (nb.min == r):
        mins += [r]
    #print(nb_leaves[0:20])
    print("___________")

#%%display this random start, nonbranch tree, highlighting all values less than root:
less_root_ff = Filter.max(nb.rootval)
nb.show(highlight_func=less_root_ff)

#%% looking at various ctrees. for x = 9001 the first branch point is 5.

#n = 2 * w
#k = 1

for x1 in range(3, 100, 2):

    print(f"iteration: {(x1 -1) // 2}")    
    #x2 = x1 + 2
    
    print(f"x1 = {x1}") #"x2 = {x2}")
    
    xse1 = collseq(x1, evens=True)
    xse2 = [] #collseq(x2, evens=True)
    xs1 = collseq(x1)
    xs2 = [] #collseq(x2)
    
    mv = 10 * max(xse1 + xse2)
    depth = max(len(xse1), len(xse2))
    
    # if depth > 50:
    #     print("depth required greater than fifty.")
    #     print(f"collseq[50]= {xse[50]}")
        
    #pval = xs[-2] # -1 is last val which is 1, -2 is first child (second from last)
    cx = Ctree(8, depth, Filter.max(mv))
    print(f"base ctree size: {cx.size}")
    
    cxo = cx.subtree(_filter=Filter.odd())
    print(f"x1 is in tree: {x1 in cx}. ") #"x2 is in tree: {x2 in cx}")
    print(f"pre prune cxo size: {cxo.size}")
    #cxo.prune(pval)
    #print(f"post prune cxo size: {cxo.size}")
    
    cxo.show(highlight=(xs1 + xs2))
    print()
    
    user_input = input("Press Enter to continue. 'q' to quit...")
    if user_input == 'q':
        break
    
    print()

#%% display it
#cxo.show(highlight=(xs1 + xs2))
