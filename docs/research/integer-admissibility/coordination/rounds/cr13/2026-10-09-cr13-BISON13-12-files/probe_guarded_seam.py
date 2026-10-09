"""BISON13/12: prerecorded toy-row guard/seam arithmetic check, NOT a cycle search."""
from __future__ import annotations
from math import gcd

U, N, R = 13, 21, 2
BITS = [1,1,0,1,0,1,1,0,1,0,1,1,0]
LOW, HIGH = 10**6, 10**7

def canonical(bits: list[int]) -> tuple[list[int],int]:
    w=best=cut=0
    for j,v in enumerate(bits,1):
        w+=len(bits)*v-sum(bits)
        if w>best: best,cut=w,j
    return bits[cut:]+bits[:cut],cut

def crt_for_block(e: list[int], a: int, m: int) -> tuple[int,int]:
    # Exact m outgoing odd exponents, including the last seam exponent
    E=P=0; u=len(e)
    for j in range(m):
        P=3*P+(1<<E); E+=e[(a+j)%u]
    q2=1<<(E+1)
    r2=((1<<E)-P)*pow(3,-m,q2)%q2
    # Exactly R+1 actual integer predecessors, the final one a 3-unit guard
    F=B=0
    for j in range(1,R+2):
        F+=e[(a-j)%u]
        B=(1<<e[(a-j)%u])*B+3**(j-1)
    q3=3**(R+1)
    r3=B*pow(1<<F,-1,q3)%q3
    J=q2*q3
    residue=(r2+q2*((r3-r2)*pow(q2,-1,q3)%q3))%J
    return residue,J

def trace(e: list[int],a: int,m: int,x: int) -> tuple[list[int],int,list[int]]:
    y=x; vertices=[x]
    for j in range(m):
        ev=e[(a+j)%len(e)]; num=3*y+1
        assert num%(1<<ev)==0 and num%(1<<(ev+1))!=0
        y=num//(1<<ev)
        assert y>0 and y%2==1
        if j<m-1: vertices.append(y)
    pred=y
    back=[x]; z=x
    for j in range(1,R+2):
        ev=e[(a-j)%len(e)]; num=(1<<ev)*z-1
        assert num%3==0; z=num//3
        assert z>0 and z%2==1
        back.append(z)
    assert all(z%3 for z in back[:-1])
    return vertices,pred,back

def main() -> None:
    assert len(BITS)==U and sum(BITS)==N-U
    b,cut=canonical(BITS)
    e=[v+1 for v in b]
    assert (1<<N)-3**U>0
    assert gcd(*[v-1 for v in e])==1
    partial=0
    for j,v in enumerate(b,1):
        partial+=v
        assert partial<=j*(N-U)//U
    blocks=[(a,min(3,U-a)) for a in range(0,U,3)]
    chosen=[]; used=set(); attempts=0
    for index,(a,m) in enumerate(blocks):
        residue,J=crt_for_block(e,a,m)
        first=residue+max(0,(LOW-residue+J-1)//J)*J
        selection=None
        for x in range(first,HIGH+1,J):
            attempts+=1
            vertices,pred,back=trace(e,a,m,x)
            if len(set(vertices))<len(vertices) or any(y in used for y in vertices):continue
            if chosen and x==chosen[-1][4]:continue
            if index==len(blocks)-1 and pred==chosen[0][2]:continue
            selection=(a,m,x,vertices,pred,back,J)
            break
        assert selection,("candidate exhaustion",a,m,J)
        chosen.append(selection);used.update(selection[3])
    all_states=[None]*U
    for a,m,x,vertices,pred,back,J in chosen:
        for j,y in enumerate(vertices):all_states[a+j]=y
    assert all(y is not None and y>0 and y%2==1 and y%3 for y in all_states)
    assert len(set(all_states))==U
    print("row",(U,N,N-U),"D",(1<<N)-3**U,"cut",cut,"word",''.join(map(str,e)))
    print("blocks",[(a,m,x,J) for a,m,x,vertices,pred,back,J in chosen])
    print("root_candidates_tested",attempts)
    for i,(a,m,x,vertices,pred,back,J) in enumerate(chosen):
        t=a+m-1; ev=e[t]; next_x=chosen[(i+1)%len(chosen)][2]
        d=(1<<ev)*next_x-3*all_states[t]-1
        assert d==(1<<ev)*(next_x-pred) and d!=0
        assert next_x%(3**(R+1))==pred%(3**(R+1))
        modulus=(1<<(ev+1))*3**(R+1)
        assert d%modulus==0,("guarded seam failure",t,d,modulus)
        for j in range(m-1):
            assert (1<<e[a+j])*all_states[a+j+1]==3*all_states[a+j]+1
        print("seam",(t,ev,d,modulus))
    print("PASS; true_edges",U-len(chosen),"nonclosing_guarded_seams",len(chosen))

if __name__=="__main__":main()
