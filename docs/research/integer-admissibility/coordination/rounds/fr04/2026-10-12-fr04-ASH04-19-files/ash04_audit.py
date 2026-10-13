#!/usr/bin/env python3
"""ASH04/19: preregistered exact source-constant checks; no Collatz search."""
from fractions import Fraction as Q
from math import comb

u=137528045312
z=80448749305
F=Q(145893750,17)
H3=Q(39975191,1088)
C8=80940545457
S=Q(1023,512)

def ceildiv(a,b):
    return -(-a//b)

def labels(ell):
    return sum(max(0,(3*r+29-2*ell)//5-2)
               for r in range(max(1,47-ell),48))

def low_word_count(ell):
    return sum(sum(1 for r in range(1,48)
                   if 2*ell+5*excess<=3*r+29)*comb(ell+excess-1,excess)
               for excess in range(3))

print("FR04 exact finite audit: ELM-CB10/HF11, ASPEN-CELLPAIR")
sum_head=95*sum((Q(8,5)**j for j in range(11)),Q(0))
claimed_head=Q(162281022873,5859375)
print("HF11 duration rational:",sum_head,"vs stated:",claimed_head,
      "strict 27695<rational<27696:",27695<sum_head<27696)
assert sum_head==claimed_head
assert 27695<sum_head<27696
assert ceildiv(27783,2)==13892
hf11low=H3-13892-Q(9888767,512)
print("HF11 all-length low-branch exact lower:",hf11low)
assert hf11low==Q(30776521,8704)
assert hf11low>3535
print("ELM CB10 labels ell / n_Qge3 / lowQcomplete count:")
for ell in range(27,45):
    n=labels(ell)
    w=low_word_count(ell)
    print(ell,n,w)
    assert n<=356
    assert n<=labels(ell-1) if ell>=28 else n==356
    assert w<=37351
assert labels(27)==356
assert ceildiv(8000000,47)==170213
assert 2*z==160897498610
assert Q(2*z,300000)<536325
cb_base=Q(8732286107,2176)-170213-37351-536325
cb_forbidden=(907337+224*9*356)*S
print("CB10 exact mass lower:",cb_base,
      "forbidden matched/unmatched upper:",cb_forbidden,
      "positive gap:",cb_base-cb_forbidden)
assert cb_base>3269110 and cb_forbidden<3250066
assert cb_base>cb_forbidden
assert (7*8000000)//12-34-9-300000==4366623

widths=(2688674476,2274365983,414308493)
assert 38*widths[0]+15*widths[1]+3*widths[2]==u
assert 50*widths[0]<u
print("ASPEN 56 source-q cell spectrum:",widths,
      "max_width/u:",Q(widths[0],u))
rows=[
    ("ALL20",F,20,4000000,Q(3440044857,1088),2824),
    ("HARD10",H3,10,1000000000,Q(21308477,1088),18),
    ("Q3_ELL25_M19",Q(21073604627,8704),19,20000000,Q(7529450987,8704),773),
    ("Q3_ELL25_M20",Q(21073604627,8704),20,20000000,Q(684346859,8704),71),
    ("Q3_ELL26_44_M20",Q(32056005465,4352),20,4000000,Q(8467384893,4352),1738)
]
print("ASPEN CELLPAIR five exact rows:")
for name,mass,m,t,claimed,pairs in rows:
    theta=2**(m-1)+30
    gaps=(u-1)//t
    L=mass-90-3*theta-56*S*(1+gaps)
    got=1+L.numerator//(1120*L.denominator)
    print(name,"theta=",theta,"T=",t,"Q_T=",gaps,"L=",L,"claim=",claimed,"pairs=",got)
    assert L==claimed,(name,L,claimed)
    assert got==pairs,(name,got,pairs)
    assert L>0
print("GNP6 weighted target 73392 distinct from matching cardinality; no capacity upper verified.")
print("PASS exact arithmetic only; semantic target inclusion and attained capacity remain separate.")
