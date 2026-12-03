"""Exact rational verification of the improved profile certificate.
Standard library only. Run without -O. Numerical search is not used here.
"""
from fractions import Fraction as F
from pathlib import Path
import json
data=json.loads(Path(__file__).with_name('profile_certificate.json').read_text())
D=data['denominator']; K=data['K']; B=data['B']; Q=data['Q']
R=F(data['ratio']); CHARGE=data['density_numerators']; HALF=data['half_probabilities']
from functools import cmp_to_key
from math import lcm

def expand(half,q):
    return half+half[-2::-1] if q%2 else half+half[::-1]
P={q:expand(HALF[q-2],q) for q in range(2,K+1)}
assert len(HALF)==K-1 and len(CHARGE)==B
assert CHARGE==CHARGE[::-1] and min(CHARGE)>=0
assert 20*sum(CHARGE)==21*B*D
assert F(21,20)*(1-F(B,Q+1))>1
for q,p in P.items():
    assert len(p)==q and p==p[::-1] and min(p)>=0 and sum(p)==D

def regions():
    points={F(0),F(1,2)}
    points.update(F(b,B) for b in range(1,B//2))
    for q in range(2,K+1):
        lo=F(1,q+1)
        for j in range(q):
            a=F(j,q-1)
            for t in (F(j,q),a,a*(1-lo),a+(1-a)*lo):
                if 0<t<F(1,2): points.add(t)
    points=sorted(points)
    for left,right in zip(points,points[1:]):
        mid=(left+right)/2
        slots=[int(q*mid) for q in range(2,K+1)]
        for t in (left,right):
            costs=[]
            for q,j in zip(range(2,K+1),slots):
                a=F(j,q-1)
                r=1-t/a if mid<a else (t-a)/(1-a)
                costs.append(max(F(1,q+1),r))
            yield t,int(B*mid),slots,costs

NODES=0
def exceeds(items,capacity,threshold):
    global NODES
    items=[(c,p) for c,p in items if c<=capacity and p>0]
    def compare(a,b):
        v=a[1]*b[0]-b[1]*a[0]
        return -1 if v>0 else 1 if v<0 else 0
    items.sort(key=cmp_to_key(compare))
    memo={}
    def search(i,room,value):
        global NODES
        NODES+=1
        if value>threshold: return True
        while i<len(items) and items[i][0]>room: i+=1
        if i==len(items): return False
        cost,profit=items[i]
        if value+room*profit//cost<=threshold: return False
        state=(i,room)
        if memo.get(state,-1)>=value: return False
        memo[state]=value
        for number in range(room//cost,-1,-1):
            if search(i+1,room-number*cost,value+number*profit):
                return True
        return False
    return search(0,capacity,0)

cases=0
for t,block,slots,costs in regions():
    charge=CHARGE[block]
    for capacity,wide in ((F(1),F(0)),(F(1,2),F(1,2)),(t,F(1))):
        if capacity==0: continue
        scale=lcm(capacity.denominator,*[a.denominator for a in costs])
        integer_capacity=int(capacity*scale)-1
        items=[]
        for q,j,cost in zip(range(2,K+1),slots,costs):
            integer_cost=int(cost*scale)
            profit=P[q][j]*scale-charge*integer_cost
            items.append((integer_cost,profit))
        base=wide+F(charge,D)*capacity
        bound=(R-base)*D*scale
        threshold=bound.numerator//bound.denominator
        assert not exceeds(items,integer_capacity,threshold)
        cases+=1
print("verified",R,"cases",cases,"nodes",NODES)

partitions=json.loads(Path(__file__).with_name('density_partitions.json').read_text())['variants']
eta=1/(F(21,20)*(1-F(B,Q+1)))
assert eta==F(1500,1547)
for initial,limit in ((50,104),(35,119)):
    data=partitions[str(initial)];classes=data['classes'];next_width=F(1,initial)
    for row in classes:
        width=F(row['width']);starts=list(map(F,row['starts']))
        assert width==next_width and width>0 and len(starts)==row['count']
        end=F(0);total=F(0)
        for start in starts:
            assert start>=end and start+width<=1
            blocks=[b for b in range(B) if start<F(b+1,B) and F(b,B)<start+width]
            total+=F(min(CHARGE[b] for b in blocks),D)
            end=start+width
        assert total==F(row['M']) and total>1/width
        next_width=1/total
    assert next_width<=F(1,Q+1)
    error=F(B*21,20*(Q+1))+1/(1-eta)+len(classes)
    assert len(classes)==(71 if initial==50 else 86) and error<limit
    print('deterministic extension:',initial,len(classes),'classes; additive error',error,'<',limit)
    print('square-root term: 2 sqrt(',2*initial,'OPT)')
