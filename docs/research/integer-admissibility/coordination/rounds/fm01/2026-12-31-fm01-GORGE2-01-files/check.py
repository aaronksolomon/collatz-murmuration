import sys

L = 60
data = {}
for line in sys.stdin:
    n, k, *counts = map(int, line.split())
    assert len(counts) == 4 and (n, k) not in data
    data[n, k] = counts
    if n % 10 == 0 and n == k:
        print("through", n, sep=",", flush=True)
assert list(data) == [(n, k) for n in range(L+1) for k in range(n+1)]
assert data[0, 0] == [0, 0, 0, 1]

def step(x):
    return (x if x % 2 == 0 else 3*x+1)//2

for n in range(1, 11):
    check = [[0]*4 for k in range(n+1)]
    for x in range(1 << n):
        y, u, v = x+1, 0, 0
        for i in range(n):
            u, v = u+x%2, v+y%2
            x, y = step(x), step(y)
            if u == v and abs(y-x) <= 1:
                if i+1 == n:
                    check[u][{0:0, 1:1, -1:2}[y-x]] += 1
                break
        else:
            if u == v and (y-x)%2:
                check[u][3] += 1
    assert check == [data[n, k] for k in range(n+1)]

terms = [(n, k, f, a, o, 2000**(L-n))
         for (n,k), (f,a,b,o) in data.items() if f or a or o]
unit = 2000**L
def test(j, direction):
    u = 1000 + direction*j
    v = u + direction
    f = a = o = 0
    for n, k, nf, na, no, factor in terms:
        scale = min(u**k*(2000-u)**(n-k),v**k*(2000-v)**(n-k))*factor
        f += scale*nf
        a += scale*na
        o += scale*no
    q = 1000*f+j*o
    b = 1000*(unit-a)-q
    assert b >= 0 and q > 0
    margin = q*q-(1000*unit-2*q)*b
    return [j, int(margin>0), q*10**6//(1000*unit), a*10**6//unit,
            o*10**6//unit, margin*10**6//(1000*unit)**2]

print("direction,j,pass,Q,a,A,margin")
for direction in [-1, 1]:
    for j in range(140):
        print(direction,*test(j, direction),sep=",",flush=True)
print("complete,280",flush=True)
