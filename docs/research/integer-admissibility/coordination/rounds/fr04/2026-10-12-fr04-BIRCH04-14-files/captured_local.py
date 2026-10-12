#!/usr/bin/env python3
"""BIRCH04/14 preregistered bounded actual local captured hard-join witness pilot."""
from fractions import Fraction
from collections import Counter
import json
U,Z=137528045312,80448749305
BSTAR=Fraction(21218888209,10)
STEPS=(900,1000,1200,1500,2000)
ELLS=(26,27,28)
ROOT_MIN=2**71+3
ROOT_MAX=2**75
H=6

def Uf(t):return t*Z//U

def af(t,h):return Fraction(3**t,2**(t+Uf(t)-h))

def val2(v):return (v&-v).bit_length()-1

def nearest_odd(p):
    y=p.numerator//p.denominator
    if y%2==0:y-=1
    z=y+2
    return y if abs(p-y)<=abs(z-p) else z

def word_residue(word):
    C,E=0,0
    for e in word:
        C=3*C+2**E
        E+=e
    M=2**(E+2)
    return pow(3,-len(word),M)*(3*2**E-C)%M,E,M

def validate_forward(X,x,s,h,word):
    states=[X];hs=[h];cs=[Fraction(X,1)/af(s,h)-x]
    for j,e in enumerate(word):
        v=3*states[-1]+1
        if val2(v)!=e:return 'wrong_exact_forward_letter',None
        y=v//2**e
        t=s+j
        nh=hs[-1]+Uf(t+1)-Uf(t)-(e-1)
        if y<2**71:return 'minimum_state',None
        if nh<0 or nh>Uf(t+1):return 'outgoing_height',None
        if not 2**nh*x<y<2**(nh+1)*x:return 'outgoing_floor',None
        p=Fraction(y,1)/af(t+1,nh)-x
        if not (0<p<BSTAR):return 'outgoing_clock',None
        if not p>cs[-1]:return 'outgoing_clock_order',None
        states.append(y);hs.append(nh);cs.append(p)
    if states[-1]%4!=3:return 'terminal_reset_marker',None
    return 'pass', (states,hs,cs)

def gen_incoming(X,x,s,h):
    now=X
    reversed_letters=[]
    older_states=[X]
    for i in range(54):
        choices=(2,4,6) if now%3==1 else (3,5,7)
        choices2=[]
        for e in choices:
            n=2**e*now-1
            if n%3!=0:continue
            prev=n//3
            if prev>0 and prev%2 and prev%3 and val2(3*prev+1)==e:
                choices2.append((e,prev))
        if len(choices2)!=2:return 'R9_bad_reverse_branch',None
        e,now=choices2[0]
        reversed_letters.append(e)
        older_states.append(now)
    f=list(reversed(reversed_letters))
    states=list(reversed(older_states))
    hh=h
    hs=[h]
    for j in range(53,-1,-1):
        t=s-54+j
        hh=hh+f[j]-1-(Uf(t+1)-Uf(t))
        hs.append(hh)
    hs=list(reversed(hs))
    if not all(0<=hh<=Uf(s-54+j) for j,hh in enumerate(hs)):
        return 'R9_height',None
    ps=[Fraction(v,1)/af(s-54+j,hh)-x for j,(v,hh) in enumerate(zip(states,hs))]
    if not all(0<p<BSTAR for p in ps):return 'R9_clock',None
    if not all(p<q for p,q in zip(ps,ps[1:])):return 'R9_clock_order',None
    if not all(2**hh*x<v<2**(hh+1)*x for v,hh in zip(states,hs)):
        return 'R9_floor',None
    if not all(v>=2**71 for v in states):return 'R9_minimum',None
    b,_,_=word_residue(f) # this is a terminal reset formula, not incoming decoder! do not use this residue
    C,Et=0,0
    for e in f:
        C=3*C+2**Et
        Et+=e
    bf=(pow(2,-Et,3**54)*C)%(3**54)
    if bf!=X:return 'R9_absolute_decoder',None
    return 'pass',(f,states,hs,ps)

summary=Counter()
found=None
for ell in ELLS:
    for r in range(1,48):
        if 2*ell>3*r+29:continue
        word=[1]*r+[2]*ell
        c,E,M=word_residue(word)
        if E<H+75:continue
        if not c or not c%2 or not c%3 or c<2**71:
            summary['cylinder_source_not_positive_odd_3free_minimum']+=len(STEPS)
            continue
        for s in STEPS:
            summary['candidate_triples']+=1
            A=af(s,H)
            target=Fraction(c,1)/A-BSTAR/2
            x=nearest_odd(target)
            if not(ROOT_MIN<=x<ROOT_MAX):
                summary['numeric_root_outside_strip']+=1
                continue
            p=Fraction(c,1)/A-x
            if not (30<p<BSTAR-Fraction(r+ell,3)):
                summary['source_scalar_clock']+=1
                continue
            status,forward=validate_forward(c,x,s,H,word)
            if status!='pass':
                summary[status]+=1
                continue
            status,inc=gen_incoming(c,x,s,H)
            if status!='pass':
                summary[status]+=1
                continue
            f,old,hi,pi=inc
            found={
                'ell':ell,'r':r,'Q':0,'s':s,'h':H,
                'E':E,'source_cylinder_modulus_bits':E+2,
                'X':str(c),'X_bits':c.bit_length(),
                'x_numeric_only':str(x),'x_bits':x.bit_length(),
                'source_P_floor':p.numerator//p.denominator,
                'outgoing_edges':len(word),'incoming_edges':len(f),
                'end_state_bits':forward[0][-1].bit_length(),
                'min_height':min(hi+forward[1]),'max_height':max(hi+forward[1]),
                'min_P_floor':min(pi+forward[2]).numerator//min(pi+forward[2]).denominator,
                'max_P_floor':max(pi+forward[2]).numerator//max(pi+forward[2]).denominator,
                'full_integer_decoder_equality':True,
                'first_12_incoming_exponents':f[:12],
                'last_12_incoming_exponents':f[-12:],
                'terminal_next_reset_mod4':forward[0][-1]%4,
                'all_positive_actual_edges':True,
                'full_original_ARR_selection': 'not shown',
                'S129_licensed_head_and_root': 'not shown',
                'attained_head_to_ancestor_gap':'not shown',
                'common_full_period_and_selected_mass':'not shown',
            }
            summary['valid_joint_local_witnesses']+=1
            break
        if found:break
    if found:break
print(json.dumps({'summary_counts':dict(summary),'witness':found,'scope':'bounded outgoing ell26..28, h6, one source; local only'},indent=2,sort_keys=True))
