LO,HI=100,2900
def run(x,step,stop):
    cnt={}; n=0
    while not stop(x):
        b=x.bit_length()-1
        cnt[b]=cnt.get(b,0)+1
        x=step(x); n+=1
        if n>10**6: return None,n,x
    v=[cnt.get(b,0) for b in range(LO,HI)]
    return v,n,x
v,n,x=run(7,lambda x:(5*x+1)//2 if x&1 else x//2,lambda x:x.bit_length()>3000)
print("5x+1 from 7: steps",n,"passed 2^3000",v is not None)
print(" mean visits per band %.4f largest %d least %d"%(sum(v)/len(v),max(v),min(v)))
v,n,x=run(3**1900,lambda x:(3*x+1)//2 if x&1 else x//2,lambda x:x==1)
print("3x+1 from 3^1900: steps",n,"reached 1",v is not None)
print(" mean visits per band %.4f largest %d least %d"%(sum(v)/len(v),max(v),min(v)))
