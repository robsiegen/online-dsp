from fractions import Fraction as F
from pathlib import Path
import json
d=json.loads(Path(__file__).with_name('randomized_lower_certificate.json').read_text())
K=d['K']; DATA=d['data']; TARGET=F('1.315072')
weights, paths, upper, masses = [], [], [], []
for i, (p, k, m, entries) in enumerate(DATA):
    assert -1 <= p < i and (p >= 0 or i == 0)
    masses.append(F(m))
    assert 1 <= k <= K and F(m) > 0
    lam = [F(0)]*K
    for item in entries:
        a, b, w = (item[0],item[0]+1,item[1]) if len(item)==2 else item
        assert 0 <= a < b <= K//2 and F(w) >= 0
        for t in range(a,b):
            assert lam[t] == 0
            lam[t] = lam[K-1-t] = F(w)
    weights.append(lam)
    path = dict(paths[p]) if p >= 0 else {}
    path[k] = path.get(k,F(0))+F(m)
    paths.append(path)
    assert path[1] == K
    if i == 0:
        assert k == 1 and F(m) == K
        widths, rows = [1], [(F(1),(K,))]
    elif p == 0:
        q = K//k
        U = max((K+k*F(m))/K,F(m)/q)
        x = F(m)/q
        widths, rows = [1,k], [(U-x,(K,0)),(x,(K-q*k,q))]
    else:
        assert DATA[p][0] == 0 and k > K//2
        a, M = DATA[p][1], masses[p]
        assert 1 < a < k
        m = F(m);q=K//a;z=(K-k)//a
        U = max((K+a*M+k*m)/K,(M+(q-z)*m)/q,m)
        C = max(F(0),M-q*(U-m))
        assert C <= z*m
        y = C/z if z else F(0)
        x = (M-C)/q
        widths = [1,a,k]
        rows = [(U-m-x,(K,0,0)), (x,(K-q*a,q,0)),
                (m-y,(K-k,0,1)), (y,(K-k-z*a,z,1))]
    cover = {w:F(0) for w in widths};U=F(0)
    for count, config in rows:
        assert count >= 0 and len(config)==len(widths)
        assert all(isinstance(z,int) and z>=0 for z in config)
        assert sum(w*z for w,z in zip(widths,config)) <= K
        U += count
        for w,z in zip(widths,config):cover[w] += count*z
    assert U > 0 and all(cover[w]>=path[w] for w in path)
    upper.append(U)

subtree = [row[:] for row in weights]
for j in range(len(DATA)-1,0,-1):
    p = DATA[j][0]
    for t,w in enumerate(subtree[j]):
        if w:subtree[p][t] += w
L,Q = F(0),F(0)
for j,(_,k,m,_) in enumerate(DATA):
    w=subtree[j];window=sum(w[:k]);cost=window
    for s in range(K-k):
        window += w[s+k]-w[s]
        cost=min(cost,window)
    L += masses[j]*cost
    Q += sum(weights[j])*upper[j]
assert Q>0 and L>TARGET*Q
assert L/Q == F(d['ratio'])
assert F('1.315072')*Q < L
print('Nodes:',len(DATA),'horizon:',K)
assert F('1.315072694203')*Q < L < F('1.315072694204')*Q
print('Decimal approximation:',float(L/Q))
print('Strictly above',TARGET)
print('Verified exact supplied ratio and strict bound 1.315072')

print('Verified: 1.315072694203 < ratio < 1.315072694204')
