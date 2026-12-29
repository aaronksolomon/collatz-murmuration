# BI01 · GALENA1/06 · Wave 7 exact run record

Mac arm64 sandbox, Python 3.9.6, CPU only. Each command below is capped at 300 seconds by timeout. Each script sets a 1 GiB data-segment ceiling and uses bounded arrays well below 8 GB. No paid work, installs or external jobs. Diagnostic search only, exact integer weights. No change of threshold after a run.

## Run 1 · finite lifting test · frozen at 22:17 Pacific

Purpose: can the critical rows in the 22:16 mixing proposal have simultaneous mean strictly below half? Characteristic two, multiplier 1+x, low length 16. Exhaust the 32768 odd low seeds and retain the least representative per time orbit with maximum at most 10, using COPPER1 22:15. Additionally test low seed 1 as an impossible control. For each representative use all 65536 lifts. For each lift and lower time u in 0..15 record the sum of weights at u and u+16 modulo x^32. Symmetrizing lifts by the half-period gives half this sum. Search for a distribution with all 16 expected sums strictly below 32 by iteratively penalizing the current largest coordinate with integer weights. Check paired sum directly at the first lift and the identity 3 times low weight plus twice high weight off the low support throughout. Also try a certificate of impossibility from the minimum cumulative sum over selected coordinates. Stop after at most 128 iterations per seed or on success or a valid separating inequality. Source recorded below before execution.

Prediction: a strict lift mixture exists for at least one representative. The control must fail. Threshold: strict at all times, exact integers. A separating inequality for every representative rules this particular critical scheme out at m=16. No numerical conclusion about other sizes or a failure to find a witness. No discarding of seeds within this test. A positive outcome would still require a noncritical-row proof.

Command: `timeout 300 python3 /tmp/galena1_bi01w7_lifts.py`. No persisted data files. If the resource cap fails to initialize do not run.

### Run 1 exact source

```python
import resource
resource.setrlimit(resource.RLIMIT_DATA, (1<<30,1<<30))
import numpy as np
N = 1<<16
mask = N-1
def orbit(g):
    for t in range(16):
        yield g
        g = (g ^ (g<<1)) & mask
pc = np.array([bin(i).count("1") for i in range(N)], dtype=np.int64)
seeds = [1]
for g in range(1,N,2):
    a = list(orbit(g))
    if g == min(a) and max(pc[a]) <= 10:
        seeds.append(g)
print("original representatives",len(seeds)-1)
def test(g):
    x = np.arange(N,dtype=np.int64) * N + g
    A = []
    for t in range(16):
        l = int(x[0]) & mask
        assert np.all((x&mask)==l)
        u = x>>16
        s = 2*pc[l]+pc[u]+pc[u^l]
        assert np.all(s==3*pc[l]+2*pc[u&(mask^l)])
        y = int(x[0])
        for i in range(16):
            y = (y^(y<<1)) & (N*N-1)
        assert s[0]==bin(int(x[0])).count("1")+bin(y).count("1")
        A.append(s)
        x = (x^(x<<1)) & (N*N-1)
    A = np.array(A)
    v = np.full(N,1<<30,dtype=np.int64)
    acc = np.zeros(N,dtype=np.int64)
    mult = np.zeros(16,dtype=np.int64)
    for j in range(128):
        counts = A @ v
        t = int(counts.argmax())
        if counts[t]<32*v.sum():
            print(hex(g),"feasible",j,"worst numerator",counts[t],"denominator",v.sum(),"support",np.count_nonzero(v),"counts",mult.tolist())
            return True
        mult[t]+=1
        acc+=A[t]
        if acc.min()>=32*(j+1):
            print(hex(g),"separated",acc.min(),32*(j+1),mult.tolist())
            return False
        v >>= np.minimum(25,(A[t]-A[t].min())//2)
        if v.max()==0: break
        v = (v<<30)//v.max()
    print(hex(g),"inconclusive",mult.tolist())
    return None
for seed in seeds:
    value = test(seed)
    if seed == 1: assert value is False
```

### Run 1 outcome

Source 9101a615. Failed at initialization before importing NumPy or generating a seed. macOS rejected the requested data limit with ValueError (current limit exceeds maximum limit). Zero cases. Charged as slot 1.

## Run 2 · repeat with a macOS RSS monitor

Same exact mathematical source from import NumPy onward, domain, hypotheses, control, predictions, stop, thresholds and discard rules as run 1, frozen at 5e66423c. Same 300 s, 8 GB outer limit. Replace the rejected data-segment limit by a child RSS monitor at 1 GiB, plus the static bound (matrix 16 by 65536 signed 64-bit entries, with a second copy during assembly and a bounded set of vectors). Command: `timeout 300 python3 /tmp/galena1_bi01w7_lifts2.py`. The following prefix replaces the first two source lines. No other change.

```python
import sys, subprocess, time
if len(sys.argv)==1:
    p=subprocess.Popen([sys.executable,__file__,"child"])
    while p.poll() is None:
        rss=subprocess.run(["/bin/ps","-o","rss=","-p",str(p.pid)],stdout=subprocess.PIPE,text=True).stdout.strip()
        if rss and int(rss)>1048576:
            p.kill()
            raise SystemExit("memory cap")
        time.sleep(0.1)
    sys.exit(p.returncode)
```

### Run 2 outcome

At bd63e4f1 the monitor was unable to launch /bin/ps (PermissionError). Parent exited. No reliable worker output captured, no mathematical conclusion. All operations were bounded by the static domain. Charged as slot 2.

## Run 3 · check peak memory within the process

Same hypotheses, exact data, seed 1 control, limits (300 s and 8 GB), predictions, stops and thresholds, no discards as run 1. Monitor the process's own peak via getrusage at initialization, each iteration and exit with a 1 GiB threshold, in addition to the direct static bound already given. No external monitor. Command: `timeout 300 python3 /tmp/galena1_bi01w7_lifts3.py`.

```python
import resource
def guard():
    assert resource.getrusage(resource.RUSAGE_SELF).ru_maxrss < (1<<30)
guard()
import numpy as np
N = 1<<16
mask = N-1
def orbit(g):
    for t in range(16):
        yield g
        g = (g ^ (g<<1)) & mask
pc = np.array([bin(i).count("1") for i in range(N)], dtype=np.int64)
seeds = [1]
for g in range(1,N,2):
    a = list(orbit(g))
    if g == min(a) and max(pc[a]) <= 10:
        seeds.append(g)
print("original representatives",len(seeds)-1)
def test(g):
    x = np.arange(N,dtype=np.int64) * N + g
    A = []
    for t in range(16):
        l = int(x[0]) & mask
        assert np.all((x&mask)==l)
        u = x>>16
        s = 2*pc[l]+pc[u]+pc[u^l]
        assert np.all(s==3*pc[l]+2*pc[u&(mask^l)])
        y = int(x[0])
        for i in range(16):
            y = (y^(y<<1)) & (N*N-1)
        assert s[0]==bin(int(x[0])).count("1")+bin(y).count("1")
        A.append(s)
        x = (x^(x<<1)) & (N*N-1)
    A = np.array(A)
    v = np.full(N,1<<30,dtype=np.int64)
    acc = np.zeros(N,dtype=np.int64)
    mult = np.zeros(16,dtype=np.int64)
    for j in range(128):
        guard()
        counts = A @ v
        t = int(counts.argmax())
        if counts[t]<32*v.sum():
            print(hex(g),"feasible",j,"worst numerator",counts[t],"denominator",v.sum(),"support",np.count_nonzero(v),"counts",mult.tolist())
            return True
        mult[t]+=1
        acc+=A[t]
        if acc.min()>=32*(j+1):
            print(hex(g),"separated",acc.min(),32*(j+1),mult.tolist())
            return False
        v >>= np.minimum(25,(A[t]-A[t].min())//2)
        if v.max()==0: break
        v = (v<<30)//v.max()
    print(hex(g),"inconclusive",mult.tolist())
    return None
for seed in seeds:
    value = test(seed)
    if seed == 1: assert value is False
guard()
print("peak bytes",resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
```

### Run 3 result at 4a07cdc4

Success in 0.14 s. The control and six of seven orbit representatives have separating multisets. The other representative gives strict feasibility, supporting the frozen prediction. Every pair-sum check passed. Here separated gives minimum sum versus threshold and the 16 time multiplicities. Feasible gives the iteration number and the worst weighted sum over mass, support size and multiplicities. The weights are recovered by the deterministic code above. The largest possible product in the update is at most $2^{60}$ and sums are at most $64\cdot2^{16}\cdot2^{30}$.

```text
original representatives 7
0x1 separated 48 32 [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
0x235 separated 161 160 [0, 0, 0, 0, 0, 1, 0, 1, 0, 0, 1, 0, 0, 1, 0, 1]
0x435 separated 96 96 [0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0]
0x465 separated 129 128 [0, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 0, 1, 0, 0, 1]
0x735 separated 161 160 [0, 0, 0, 0, 0, 1, 0, 1, 0, 0, 1, 0, 0, 1, 0, 1]
0x135f feasible 43 worst numerator 318406670424 denominator 10000363720 support 816 counts [0, 0, 2, 4, 1, 10, 0, 2, 1, 5, 3, 3, 0, 4, 3, 5]
0x193f separated 68 64 [0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0]
0x1abb separated 98 96 [0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1]
peak bytes 43073536
```

This is only the critical-time condition. No inference yet for the other times or the full maximum.

## Run 4 · column bias test, 22:19 Pacific

Exact integer reproduction of run 3 restricted to the successful orbit 0x135f. Use the same training algorithm and verify worst score and mass. Symmetrize by XOR of the low seed. For all 32 times compute the 16 marginal sign numerators of high positions. Report the sum of maxima of absolute consecutive-time biases for each transition, normalized by the total mass. Compare that sum with 16 minus the low weight at the next time. In addition compare with 16 minus half this weight, and with 16 for the critical-time sum of signed weights. Control: symmetrization must give zero bias on high positions where the low bit is 1. Check: the terminal transition wraps modulo 32. No row discarded.

Prediction: the crude conditional-bias bound fails at least once at the strict 16 minus full next weight cutoff. If it passes everywhere it certifies a counterexample in the limit by simultaneous martingale concentration. If the relaxed cutoff passes, the powers of two and other sparse shifts will be addressed separately. Use peak accounting as run 3. Static allocation below 256 MiB, threshold 1 GiB, time cap 300 seconds, 8 GB hard round limit. Command: `timeout 300 python3 /tmp/galena1_bi01w7_lifts4.py`. Full source to follow before execution.

### Run 4 script

```python
import resource
def guard():
    assert resource.getrusage(resource.RUSAGE_SELF).ru_maxrss < (1<<30)
guard()
import numpy as np
N = 1<<16
mask = N-1
def orbit(g):
    for t in range(16):
        yield g
        g = (g ^ (g<<1)) & mask
pc = np.array([bin(i).count("1") for i in range(N)], dtype=np.int64)
seeds = [1]
for g in range(1,N,2):
    a = list(orbit(g))
    if g == min(a) and max(pc[a]) <= 10:
        seeds.append(g)
print("original representatives",len(seeds)-1)
def test(g):
    x = np.arange(N,dtype=np.int64) * N + g
    A = []
    for t in range(16):
        l = int(x[0]) & mask
        assert np.all((x&mask)==l)
        u = x>>16
        s = 2*pc[l]+pc[u]+pc[u^l]
        assert np.all(s==3*pc[l]+2*pc[u&(mask^l)])
        y = int(x[0])
        for i in range(16):
            y = (y^(y<<1)) & (N*N-1)
        assert s[0]==bin(int(x[0])).count("1")+bin(y).count("1")
        A.append(s)
        x = (x^(x<<1)) & (N*N-1)
    A = np.array(A)
    v = np.full(N,1<<30,dtype=np.int64)
    acc = np.zeros(N,dtype=np.int64)
    mult = np.zeros(16,dtype=np.int64)
    for j in range(128):
        guard()
        counts = A @ v
        t = int(counts.argmax())
        if counts[t]<32*v.sum():
            print(hex(g),"feasible",j,"worst numerator",counts[t],"denominator",v.sum(),"support",np.count_nonzero(v),"counts",mult.tolist())
            return v
        mult[t]+=1
        acc+=A[t]
        if acc.min()>=32*(j+1):
            print(hex(g),"separated",acc.min(),32*(j+1),mult.tolist())
            return False
        v >>= np.minimum(25,(A[t]-A[t].min())//2)
        if v.max()==0: break
        v = (v<<30)//v.max()
    print(hex(g),"inconclusive",mult.tolist())
    return None
g=0x135f
v=test(g)
assert v.sum()==10000363720
v=v+v[np.arange(N)^g]
M=int(v.sum())
x=np.arange(N,dtype=np.int64)*N+g
B=[]
L=[]
for i in range(32):
    b=np.array([int(v@(1-2*((x>>(16+j))&1))) for j in range(16)],dtype=np.int64)
    assert all(b[j]==0 for j in range(16) if (x[0]>>j)&1)
    B.append(b)
    L.append(int(pc[x[0]&mask]))
    x=(x^(x<<1))&(N*N-1)
assert x[0]==g and np.array_equal(B[:16],B[16:])
print("mass",M)
for i in range(32):
    j=(i+1)%32
    m=np.maximum(abs(B[i]),abs(B[j])).sum()
    score=(2*L[i]+16)*M-B[i].sum()
    assert score<32*M
    if i<16:print(i,L[i],m,(16-L[j])*M-m,(32-L[j])*M-2*m,32*M-score,min(B[i]),max(B[i]))
assert max((2*L[i]+16)*M-B[i].sum() for i in range(32))==2*318406670424
guard()
print("peak bytes",resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
```

### Run 4 result, source 45dbe5c1

Exit 0 in 0.14 s. The first 16 times are printed, second half verified identical. Columns are time, low weight, sum of absolute consecutive maxima in mass units, strict slack, twice relaxed slack, twice critical-time slack, smallest and largest signed numerator.

```text
original representatives 7
0x135f feasible 43 worst numerator 318406670424 denominator 10000363720 support 816 counts [0, 0, 2, 4, 1, 10, 0, 2, 1, 5, 3, 3, 0, 4, 3, 5]
mass 20000727440
0 9 144044630240 15961189280 191928198080 48292886000 0 16441117744
1 8 149909128544 10096690976 180199201472 62189770752 -13077914096 19243591824
2 8 130806591904 29199227616 218404274752 19753457728 -11118418640 18805697360
3 8 110764769392 29240322688 238487192336 11510583936 -13077914096 11337940016
4 9 128256214416 -8251849776 183503574848 23373648400 0 11976639792
5 10 138795631680 21210187840 202426195200 7933148448 0 19921594160
6 8 138106540160 41900006800 223805105680 36344958592 -8542292176 18151404688
7 7 138249686896 1755405184 183517357328 112855907568 -8392896688 15614682864
8 9 135381222720 24624596800 209255013120 50139297552 0 19277913680
9 8 128969260880 11035831200 202078209360 15840408256 -13077914096 11227795376
10 9 162224379968 -2218560448 155568698624 43668845200 0 18805697360
11 8 128527134128 11477957952 202962462864 88379225696 -4888696976 18660689040
12 9 132474103024 7530989056 195068525072 37026829616 0 16717303216
13 9 131543929264 8461162816 196928872592 3209937232 -13077914096 15437744688
14 9 138180554512 1824537568 183655622096 4809062032 -11094733936 18468501232
15 9 135727112624 4277979456 188562505872 40634569040 0 18248160976
peak bytes 44285952
```

Control passed. The prediction holds. The strict allowance fails at times 4 and 10 only. The relaxed slack is always positive. Importantly at both exceptions **all high single-bit biases are nonnegative**. This suggests a second moment estimate just for the logarithmically many exceptional shifts. The proof belongs in the live file.

## Run 5 · small simultaneous certificate, 22:21 Pacific

Purpose: remove the exceptional-time analysis from the function-field proof at 22:21, and give a small reproducible certificate. $m=16$, low seed 135f, $y=1+x$, all 65536 high lifts symmetrized by adding the low seed. Control seed 1 must violate the critical test. For each time u from 0 to 15 compute the symmetrized vector of high signs as in run 4. For equal-weight multisets of lifts seek a strict positive minimum slack on BOTH families $16-2l_u+\sum b_{u,n}$ and $16-l_{u+1}-\sum\max(|b_{u,n}|,|b_{u+1,n}|)$ over all 16 times (wrap by symmetrization). These are rational values scaled by the number of representatives. Use an exact integer greedy or local replacement search, deterministic pseudorandom tie-breaking allowed. Up to 3000 construction steps with Walsh scoring, bounded local improvements, no enumeration claim. Recheck any witness by direct paired-row integer weights over all 32 times. Retain smallest successful multiset seen, plus the strongest slack reached. If none, report the best minimum and keep the earlier argument.

Prediction: a strict law exists with at most 128 representatives. Threshold strictly positive throughout. No discards after the test. No claim of a finite orbit witness. Run 5 is a new sufficient condition search. Same Python/NumPy process, peak guard 1 GiB, static arrays under 256 MiB, hard 8 GB, timeout 300 seconds. Command: `timeout 300 python3 /tmp/galena1_bi01w7_lifts5.py`. Source follows before execution.

### Run 5 source

```python
import resource
import numpy as np
def guard():
    assert resource.getrusage(resource.RUSAGE_SELF).ru_maxrss < 1<<30
N=65536
g=0x135f
def table(seed):
    x = (np.arange(N,dtype=np.int64)<<16)+seed
    low = []
    Z = np.zeros((N,16,16),dtype=np.int8)
    for t in range(16):
        l=int(x[0])&65535
        low.append(bin(l).count('1'))
        for n in range(16):
            if not (l>>n)&1:
                Z[:,t,n]=1-2*((x>>(16+n))&1)
        x=(x^(x<<1))&0xffffffff
    return Z,np.array(low)
def test(S,k,l):
    roll=np.roll(S,-1,axis=-2)
    return np.concatenate(((16-2*l)*k+S.sum(-1),(16-np.roll(l,-1))*k-np.maximum(abs(S),abs(roll)).sum(-1)),axis=-1)
control,lc=table(1)
assert lc[15]==16 and np.all(control[:,15,:]==0)
del control
Z,L=table(g)
glyph=Z[0].astype(np.int64)
idx=sum(((Z[1<<i]!=glyph).astype(np.int64)<<i) for i in range(16))
def walsh(C):
    a=np.zeros(N,dtype=np.int64)
    np.add.at(a,idx,C*glyph)
    for i in range(16):
        r=a.reshape((-1,2,1<<i))
        t=r[:,0,:].copy()
        r[:,0,:]+=r[:,1,:]
        r[:,1,:]=t-r[:,1,:]
    return a
def direct(pool):
    X=np.zeros((32,16),dtype=np.int64)
    for z in pool:
        for R in (z,z^g):
            x=g+(int(R)<<16)
            for t in range(32):
                assert bin(x&65535).count('1')==L[t%16]
                for i in range(16):
                    X[t,i]+=1-2*((x>>(16+i))&1)
                x=(x^(x<<1))&0xffffffff
    assert (X[:16]==X[16:]).all()
    assert np.all(X[:16]==2*Z[pool].sum(axis=0))
    return test(X[:16]//2,len(pool),L)
rng=np.random.default_rng(912)
best=-100
den=1
small=None
def save(pool):
    global best,den,small
    k=len(pool)
    slack=test(Z[pool].sum(axis=0),k,L)
    v=int(slack.min())
    if v*den>best*k:
        best,den=v,k
        globals()['strong']=list(pool)
    if v>0 and (small is None or k<len(small)):
        assert np.all(direct(pool)==slack)
        small=list(pool)
        print('success',k,v,flush=True)
def score(F,k):
    z=np.maximum(0,k-16*F)
    return (z*z).sum(axis=-1)
def candidates(S,k):
    f=np.maximum(0,k-16*test(S,k,L))
    T=np.roll(S,-1,axis=0)
    m=(abs(S)>abs(T))*2+(abs(S)==abs(T))
    A=np.broadcast_to(2*f[:16,None],(16,16)).copy()
    A-=(m*f[16:,None]+np.roll((2-m)*f[16:,None],1,axis=0))*np.sign(S)
    a=walsh(A)
    pick=np.argpartition(a,-256)[-256:]
    return np.concatenate((pick,rng.integers(N,size=256)))
def step(pool,i=None):
    k=len(pool)+int(i is None)
    S=Z[pool].sum(axis=0) if pool else np.zeros((16,16),dtype=np.int64)
    if i is not None: S-=Z[pool[i]]
    pick=candidates(S,k)
    penalty=score(test(S+Z[pick],k,L),k)
    p=int(pick[rng.choice(np.flatnonzero(penalty==penalty.min()))])
    if i is None: pool.append(p)
    elif penalty.min()<=score(test(S+Z[pool[i]],k,L),k):pool[i]=p
    save(pool)
    guard()
pool=[]
count=0
for k in range(1,129):
    step(pool)
    count+=1
    if k>=4:
        for j in range(18):
            step(pool,int(rng.integers(k)))
            count+=1
    if small is not None and k>=max(len(small)+10,32):break
assert count<=3000
print("calls",count,"best",best,den)
for name,a in [('first',small),('strong',strong)]:
    if a is not None:
        print(name, ' '.join('%04x'%p for p in a))
        print("slacks",direct(a).tolist())
print('peak',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
```

### Run 5 results at 354df528

Success. Time 1.47 s, static memory check passed. Only eight representatives needed and all strict slacks directly verified, minimum 2 at denominator 8. First half of slack vector corresponds to the critical tests. Second half is the stronger intermediate test. Prediction supported. Seed 1 control passed.

```text
success 8 2
calls 554 best 2 8
first 444c 1e1e 132f a60e fe19 1357 5991 1346
slacks [8, 10, 6, 16, 2, 2, 6, 16, 14, 2, 6, 4, 8, 4, 2, 4, 28, 28, 18, 20, 2, 12, 30, 12, 18, 18, 32, 26, 14, 10, 18, 20]
strong 444c 1e1e 132f a60e fe19 1357 5991 1346
slacks [8, 10, 6, 16, 2, 2, 6, 16, 14, 2, 6, 4, 8, 4, 2, 4, 28, 28, 18, 20, 2, 12, 30, 12, 18, 18, 32, 26, 14, 10, 18, 20]
peak 59785216
```

The eight words and their XOR translates by 135f are the entire certificate. The existence proof does not depend on the search method. A direct check needs only integer shifts and population counts. No other run needed for this claim.

## Run 6 · fully explicit orbit against the half-period bound

Source precursor, 22:24 Pacific. Same eight masks, hexadecimal low 135f. For $K=2^a$, $0\le a\le10$, test the 32K bit seed defined at 22:23 by the following deterministic sequence. For each trial start the unsigned 32-bit state at the trial index starting at 1. For each $i=0,\ldots,K-1$ update in order by XOR with self shifted left 13, right 17, left 5 (truncate at 32 bits after each). Select the zero-based mask indexed by the low three bits and XOR with 135f if bit 3 set. Trial caps by increasing $a$ are 256, 256, 1024, 2048, 4096, 4096, 2048, 1024, 512, 128, 32. First check all critical times by summing the K small lifts directly. Discard if any reaches half. Otherwise check ALL times by ordinary truncated polynomial steps. First strict witness in this order ends the search. Record the trial, K, weights at the critical times, maximum and when first attained, or none at limits. For a witness verify the critical weights against the full orbit at each multiple of K and verify period closure. Control: seed 1 at 32 has peak 32 by direct steps. A mistake in the control or witness consistency voids the positive finding. No minimality inference from finite trials.

Prediction: at least one explicit witness by K=1024. The strict threshold is maximum below $16K$. This is additional to the asymptotic proof and is not a test of the quarter-width bound. Command: `timeout 300 sh -c 'clang -O3 -std=c11 /tmp/galena1_bi01w7_finite.c -o /tmp/galena1_bi01w7_finite && /tmp/galena1_bi01w7_finite'`, macOS arm64, 300 seconds and 8 GB ceiling. Fixed arrays below 1 MiB, no dynamic allocations in the program. Source follows in a separate commit before execution.

### Run 6 source

```c
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
static const uint32_t masks[] = {0x444c,0x1e1e,0x132f,0xa60e,0xfe19,0x1357,0x5991,0x1346};
static const unsigned caps[] = {256,256,1024,2048,4096,4096,2048,1024,512,128,32};
static uint64_t X[512], G[512];
static uint32_t next_state(uint32_t v) {
    v ^= v<<13;
    v ^= v>>17;
    v ^= v<<5;
    return v;
}
int main(void){
    uint32_t control=1;
    int cmax=0;
    for(int u=0;u<32;u++){
        int w=__builtin_popcount(control);
        if(w>cmax)cmax=w;
        control ^= control<<1;
    }
    assert(control==1 && cmax==32);
    printf("control %d\n",cmax);
    for(unsigned a=0;a<=10;a++){
        unsigned K=1u<<a, q=32*K, W=(q+63)/64, full=0;
        for(unsigned trial=1;trial<=caps[a];trial++){
            unsigned key[32]={0};
            uint32_t v=trial;
            memset(G,0,sizeof G);
            for(unsigned i=0;i<K;i++){
                v=next_state(v);
                uint32_t R=masks[v&7]^((v&8)?0x135fu:0);
                uint32_t f=0x135fu+(R<<16);
                for(unsigned n=0;n<32;n++){
                    unsigned j=i+K*n;
                    if((f>>n)&1)G[j/64]|=UINT64_C(1)<<(j%64);
                }
                for(unsigned u=0;u<32;u++){
                    key[u]+=__builtin_popcount(f);
                    f ^= f<<1;
                }
            }
            int drop=0;
            for(unsigned u=0;u<32;u++)if(key[u]>=q/2)drop=1;
            if(drop)continue;
            full++;
            memcpy(X,G,sizeof G);
            unsigned max=0,first=0;
            for(unsigned t=0;t<q;t++){
                unsigned w=0;
                uint64_t carry=0;
                for(unsigned k=0;k<W;k++){
                    uint64_t old=X[k];
                    w+=__builtin_popcountll(old);
                    X[k]=old^(old<<1)^carry;
                    carry=old>>63;
                }
                if(q==32)X[0]&=UINT64_C(0xffffffff);
                if(t%K==0)assert(w==key[t/K]);
                if(w>max)max=w,first=t;
            }
            assert(memcmp(X,G,sizeof G)==0);
            if(max<q/2){
                printf("K=%u q=%u trial=%u full=%u max=%u first=%u\n",K,q,trial,full,max,first);
                for(int u=0;u<32;u++)printf("%u%c",key[u],u==31?'\n':' ');
                return 0;
            }
        }
        printf("K=%u trials=%u full=%u no witness\n",K,caps[a],full);
    }
    return 0;
}
```

### Run 6 outcome, source ee3493aa

Exit 0 in 0.54 s including compilation. Full result:

```text
control 32
K=1 trials=256 full=0 no witness
K=2 trials=256 full=0 no witness
K=4 trials=1024 full=0 no witness
K=8 trials=2048 full=0 no witness
K=16 trials=4096 full=0 no witness
K=32 trials=4096 full=0 no witness
K=64 q=2048 trial=1114 full=1 max=1023 first=1856
973 998 1001 964 1007 1018 1006 963 954 1015 975 1006 974 991 1015 984 959 980 987 954 991 1018 998 967 952 1017 991 1012 970 1023 1017 1002
```

All checks passed, including agreement at each critical time and return to the starting 2048-bit vector. Prediction supported. This is a specific upper bound, without a minimality claim. A second reader can reproduce it without the search by using trial 1114, K=64. The generator defines every bit of the witness.

## Run 7 · peak segments for K3, 22:27 Pacific

Integers. For each depth $1\le B\le18$, enumerate every unit modulo $3^B$ once in the orbit of 2. Count the middle-half changes $3^B<4(2^i r\bmod3^B)<3^{B+1}$ in the first $4B$ positions for every starting $r$, with cyclic continuation. Record minima, the first minimizing unit in orbit order and number of starts attaining each minimum. Verify the period, total hit count per period from 05 §5.3, first witness by integer division, and for B through 7 verify minimum and multiplicity by looping over units directly. Independent controls: replace denominator by $4^B$, numerator 1 (terminating binary expansion), count transitions in the first $4B+1$ fractional digits, and at dyadic B compare adjacent coefficients in degrees 0 to $4B$ of the reciprocal series of $(1+x)^B$ and $(1+x+x^2)^B$ via the Frobenius recurrence.

Prediction: $16$ times the minimum is at least $4B$ for each B. The dependent and polynomial controls eventually fail this threshold. A single integer failure withdraws that constant and is recorded with witness. If controls have not yet failed at the cutoff, give the analytic reason beyond the sample. Do not discard any B. This tests only the horizontal direction, not C49 or the whole band criterion. No asymptotic extrapolation counted as proof.

Command: `timeout 300 sh -c 'clang -O3 -std=c11 /tmp/galena1_bi01w7_peak.c -o /tmp/galena1_bi01w7_peak && /tmp/galena1_bi01w7_peak'`. macOS arm64, 300 seconds, 8 GB, fixed storage below 1 MiB. Source in a second commit before execution.

### Run 7 source

```c
#include <stdint.h>
#include <assert.h>
#include <stdio.h>
static int hit(uint32_t a,uint32_t q){return 4*a>q && 4*a<3*q;}
static uint32_t step(uint32_t a,uint32_t q){return 2*a>=q?2*a-q:2*a;}
static int digits(uint64_t a,uint64_t q,int length){
    int changes=0,prev=-1;
    for(int i=0;i<=length;i++){
        a*=2;
        int b=a/q;
        a%=q;
        if(prev!=-1 && b!=prev)changes++;
        prev=b;
    }
    return changes;
}
static int poly(int B,int tri){
    int a[73]={1},c=0;
    for(int i=1;i<=4*B;i++){
        if(i>=B)a[i]^=a[i-B];
        if(tri && i>=2*B)a[i]^=a[i-2*B];
        c+=a[i]!=a[i-1];
    }
    return c;
}
int main(void){
    uint32_t q=1;
    puts("B period minimum first multiplicity dependent binomial trinomial");
    for(int B=1;B<=18;B++){
        q*=3;
        uint32_t P=2*(q/3),a=1,b=1,r=0,count=0;
        int window=0,minimum=4*B+1,sum=0;
        for(int i=0;i<4*B;i++) {window+=hit(b,q);b=step(b,q);}
        uint32_t startb=b;
        for(uint32_t t=0;t<P;t++){
            assert(t==0 || a!=1);
            if(window<minimum){minimum=window;r=a;count=0;}
            if(window==minimum)count++;
            sum+=hit(a,q);
            window+=hit(b,q)-hit(a,q);
            a=step(a,q);
            b=step(b,q);
        }
        assert(a==1 && b==startb && sum==(int)(q/3)+(B%2?1:-1));
        assert(digits(r,q,4*B)==minimum);
        if(B<=7){
            int m=4*B+1;
            uint32_t cnt=0;
            for(uint32_t i=1;i<q;i++)if(i%3){
                int v=digits(i,q,4*B);
                if(v<m){m=v;cnt=0;}
                if(v==m)cnt++;
            }
            assert(cnt==count && m==minimum);
        }
        printf("%d %u %d %u %u %d ",B,P,minimum,r,count,digits(1,UINT64_C(1)<<(2*B),4*B));
        if((B&(B-1))==0)printf("%d %d\n",poly(B,0),poly(B,1));else puts("- -");
    }
    return 0;
}
```

### Run 7 output, source 63b176b9

Exit 0, 1.10 s including compilation. All checks passed. The first minimizing unit is in powers-of-2 order. The polynomial columns use only dyadic B. No skipped starting units.

```text
B period minimum first multiplicity dependent binomial trinomial
1 2 4 1 2 2 0 2
2 6 2 1 2 2 8 6
3 18 5 1 2 2 - -
4 54 5 7 6 2 8 6
5 162 7 23 14 2 - -
6 486 6 173 10 2 - -
7 1458 8 1160 10 2 - -
8 4374 8 6388 36 2 8 6
9 13122 10 18758 42 2 - -
10 39366 7 55330 2 2 - -
11 118098 8 33257 2 2 - -
12 354294 9 282326 4 2 - -
13 1062882 11 1198102 6 2 - -
14 3188646 12 4705756 10 2 - -
15 9565938 11 11656838 8 2 - -
16 28697814 11 43025704 2 2 8 6
17 86093442 11 8071075 6 2 - -
18 258280326 13 11580755 18 2 - -
```

Prediction supported at these depths. Smallest observed fraction 11/68 at B=17. Dependent threshold first fails at B=9. The binomial has zero transitions at B=1. At dyadic B at least 2 the polynomial counts stay 8 and 6 since the coefficients are confined to multiples of B. They fail for all dyadic B at least 64 and 32 respectively. These are controls on the reduction only.

## Run 8 · direct order of the short certificate, 22:35 Pacific

Final slot. This is a different family from COPPER1's search. No fitting of a law. Use exactly the sixteen words from the proved bias lists at 22:23 once each, so $K=16$, $q=512$. List them first as eight masks then their eight translates by XOR with 135f, then in adjacent pairs, then all index permutations $i\mapsto(ai+b)\bmod16$ of the first ordering with odd $1\le a<16$, $0\le b<16$ (including repetitions). Test 130 orders. Check **all** 512 times per order. Verify each weight word in two ways, by direct time iteration and by independent Lucas expansion of the multiplier over the submasks of t. Check unit, closure, the seed 1 peak of 512, and equality of the 32 critical weights across all orders. No dropping of failures. Record first and best including their explicit words, attained maxima and count of strict successes. Minimize by maximum then order number. Predict at least one maximum below 256, at least one attaining the lower bound from the common critical times. No assertion of least period for a possible counterexample. Stop on any verification failure.

Mac Python 3.9.6, exact arithmetic, static sizes below 1 MiB apart from interpreter, per-process 1 GiB peak check, 8 GB and 300 s cap. Command: `timeout 300 python3 /tmp/galena1_bi01w7_short.py`. No other numerical run follows.

### Run 8 source

```python
import resource
g = 0x135f
A = [0x444c,0x1e1e,0x132f,0xa60e,0xfe19,0x1357,0x5991,0x1346]
L = A + [r^g for r in A]
orders = [L, [s for r in A for s in (r,r^g)]]
orders += [[L[(a*i+b)%16] for i in range(16)] for a in range(1,16,2) for b in range(16)]
mask=(1<<512)-1
def orbit(G):
    assert G&1
    P=G
    weights=[]
    for t in range(512):
        Q=0
        s=t
        while True:
            Q^=G<<s
            if s==0: break
            s=(s-1)&t
        assert P==(Q&mask)
        weights.append(bin(P).count("1"))
        P=(P^(P<<1))&mask
    assert P==G
    return weights
assert max(orbit(1))==512
result=[]
for i,o in enumerate(orders):
    assert sorted(o)==sorted(L)
    G=sum((((g+(r<<16))>>j)&1)<<(j*16+k) for k,r in enumerate(o) for j in range(32))
    W=orbit(G)
    if i==0: critical=W[::16]
    assert critical==W[::16]
    M=max(W)
    result.append((M,i,W.index(M),max(w for t,w in enumerate(W) if t%16),G))
    assert resource.getrusage(resource.RUSAGE_SELF).ru_maxrss < (1<<30)
print("control 512, orders",len(result),"successes",sum(r[0]<256 for r in result),"critical peak matches",sum(r[0]==max(critical) for r in result))
print("critical",critical)
for name,r in (("first",result[0]),("best",min(result))):
    M,i,t,z,G=r
    print(name,i,M,t,z,"hex",format(G,"0128x"))
    print("order",*(format(a,"04x") for a in orders[i]))
print("peak bytes",resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
```

### Run 8 results, source d242adc274

Executed the recorded source once, exit 0. The command took under one second. On this host the printed RSS is the native `ru_maxrss` field, so its unit follows the platform.

```text
control 512, orders 130 successes 130 critical peak matches 130
critical [248, 246, 250, 240, 254, 254, 250, 240, 242, 254, 250, 252, 248, 252, 254, 252, 248, 246, 250, 240, 254, 254, 250, 240, 242, 254, 250, 252, 248, 252, 254, 252]
first 0 254 64 221 hex 18185151181809f652521b1b41be1be440405ea104048d72e01f50af51ae8b74000000000000ffff00000000ffffffff0000ffff0000ffffffffffffffffffff
order 444c 1e1e 132f a60e fe19 1357 5991 1346 5713 0d41 0070 b551 ed46 0008 4ace 0019
best 0 254 64 221 hex 18185151181809f652521b1b41be1be440405ea104048d72e01f50af51ae8b74000000000000ffff00000000ffffffff0000ffff0000ffffffffffffffffffff
order 444c 1e1e 132f a60e fe19 1357 5991 1346 5713 0d41 0070 b551 ed46 0008 4ace 0019
peak bytes 10338304
```

All 130 trials pass, with the same peak 254 at time 64. They include repeated orders. The first order alone suffices. Its noncritical maximum is 221. Lucas expansion agrees at all times, including for the control. This is the eighth and last attempt, including the two initial setup failures. No computation remains running.
