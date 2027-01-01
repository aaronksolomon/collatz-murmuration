import math
J=300000
def fwd(a,b): return (a+b,(a+2*b+1)>>1) if a&1 else (b,a>>1)
def word_fwd(a,b):
    e=bytearray(J); a0,b0=a,b; closed=False
    for t in range(J):
        e[t]=a&1; a,b=fwd(a,b)
        if a==a0 and b==b0: closed=True
    return e,closed
def word_bwd(a,b):
    e=bytearray(J); a0,b0=a,b; closed=False
    for t in range(J):
        u=2*a+1
        if u*u>8*b*b: a,b=2*b,a
        else: e[t]=1; a,b=2*a-2*b+1,2*b-1-a
        assert a>=0 and b>=0
        if a==a0 and b==b0: closed=True
    return e,closed
def word_5(x):
    e=bytearray(J); x0=x; closed=False
    for t in range(J):
        e[t]=x&1; x=(5*x+1)>>1 if x&1 else x>>1
        if x==x0: closed=True
    return e,closed
def report(name,e,c,closed):
    sd=math.sqrt(c*(1-c)); j=0; best=0.0; at=0
    for t in range(J):
        j+=e[t]; n=t+1
        if n>=1000:
            d=(j-c*n)/(sd*math.sqrt(n))
            if abs(d)>abs(best): best=d; at=n
    end=(j-c*J)/(sd*math.sqrt(J)); m=j/J
    ac=[]
    for k in range(1,7):
        s=sum((e[t]-m)*(e[t+k]-m) for t in range(J-k))
        ac.append(s/((J-k)*m*(1-m)))
    blocks=[sum(e[i:i+500]) for i in range(0,J,500)]
    mb=sum(blocks)/len(blocks); vb=sum((x-mb)**2 for x in blocks)/(len(blocks)-1)
    print(name,"| odd share %.5f coin %.5f | dev at end %+.3f | largest %+.3f at J=%d | closed %s"%(m,c,end,best,at,closed))
    print("   autocorrelations lags 1-6:"," ".join("%+.4f"%x for x in ac),"| block-500 variance ratio %.3f"%(vb/(500*c*(1-c))))
q=1-1/math.sqrt(2)
e,cl=word_fwd(7,5); report("(a) tower forward 7+5pi ",e,0.5,cl)
e,cl=word_bwd(7,5); report("(b) tower backward 7+5pi",e,q,cl)
e,cl=word_5(7);     report("(c) 5x+1 from 7         ",e,0.5,cl)
e,cl=word_fwd(11,8);report("(d) 18-cycle (control)  ",e,0.5,cl)
