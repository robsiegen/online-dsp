"""Independent exact checks of the new constants and profile certificate."""
from fractions import Fraction as F
from math import lcm
from pathlib import Path
import argparse, json, sys, time

base=Path(__file__).parent
root=base.parent

def log_bounds(x,n=45):
    z=(x-1)/(x+1)
    lo=2*sum(z**(2*k+1)/F(2*k+1) for k in range(n))
    return lo,lo+2*z**(2*n+1)/((2*n+1)*(1-z*z))

def analytic():
    l2,u2=log_bounds(F(2));l15,u15=log_bounds(F(3,2))
    assert F(92,9)+sum(1-F(1,q) for q in range(3,18))<24
    # Nested deterministic duration grids: all constants in the final proof.
    assert F(3,2)**5 < 2**3
    assert u2 < F(25,36)
    assert F(5,36) < F(3,16)
    assert F(8,15)*F(5,36)**2 == F(5,486)
    assert F(5,36)+F(5,486) < F(3,20)
    assert F(5,9)+F(5,54)*F(19,6)-F(141,40) < -F(5,2)
    assert F(31,4)+F(5,72) == F(563,72)
    assert F(563,72)**2 < 6*F(16,5)**2
    assert F(5,4)*F(7,2) < F(563,72)
    # First-phase endpoint checks; convexity/monotonicity is proved in text.
    assert (F(69,40)*F(8,3))**2 < F(16,5)**2*(1+F(8,3))
    assert (4+F(9,40)*19)**2 < F(16,5)**2*20
    for rr in range(50): assert rr <= F(2**rr,4)+2
    # Wider classes: every affine envelope is checked at its breakpoints.
    # Each tuple gives g(t),g(1-t), including both one-sided values at 1/2.
    knots=[(F(0),F(1),F(0)),(F(1,3),F(2,3),F(1,3)),
           (F(1,2),F(2,3),F(1,2)),(F(1,2),F(1,2),F(2,3)),
           (F(2,3),F(1,3),F(2,3)),(F(1),F(0),F(1))]
    # Occupied-width refinement with class ratio 12/5.
    b=F(12,5);L,U=log_bounds(b)
    c_lo=(3*l15+F(2,5))/U;c_hi=(3*u15+F(2,5))/L
    final_lo=1+(3*l15+F(59,85))/U
    final_hi=1+(3*u15+F(59,85))/L
    assert F(3182274351860,10**12)<final_lo<final_hi<F(3182274351861,10**12)
    assert final_hi<F(3182275,10**6)
    assert 2*u2-l15/2-1<F(1,5)
    for t,g,gr in knots:
        value=F(25,119)*g+F(60,119)*gr
        assert value<=F(60,119)
        assert value<=F(25,119)+F(55,119)*t
        # Normalize a=1; dependence on b/a is affine on [0,2/3].
        for r in (F(0),F(2,3)):
            assert g+r*gr <= 1-(F(2,3)-r)*t
        # For a>=b the error supremum is max(a,2a/3+b/2).
        # The latter expression changes branch at b/a=2/3.
        for r in (F(0),F(2,3),F(1)):
            assert g+r*gr <= max(F(1),F(2,3)+r/2)
    assert 1/b-1/(b+1)==F(25,204)<F(64,119)
    assert F(25,119)-F(64,119)/4 == F(9,119)
    assert F(25,119)+F(130,357)/4 == F(215,714)
    assert (F(25,119)+F(60,119))/2 == F(5,14)
    assert F(12,5)+1+F(60,119) == F(2323,595)
    # Ten terms suffice for the displayed strict decimal comparisons.
    l10,u10=log_bounds(F(12,5),10);la,ua=log_bounds(F(3,2),10)
    assert 1+(3*ua+F(59,85))/l10 < F(3182275,10**6)
    assert F(9,5)<F(119,65)
    assert F(1,21)<F(10,153)
    assert F(1,3)-F(2,7)==F(1,21)
    assert F(25,204)*(b/3+(b/3-1)*F(4,3))==F(10,153)
    for x in (F(1),b):
        assert max(F(1,2)+F(5,14)*x,1+F(9,119)*x)==F(1457,1666)+F(335,1666)*x
    cstar=c_hi+1/(5*L)
    small=cstar+F(2,3)*(1+F(5,17)/L+F(37,357))
    assert 2<c_lo+1/(5*U) and small<F(304,100)<final_lo
    l18,u18=log_bounds(F(9,5))
    delta=-l18/6+F(23,102)*F(4,5)
    mid0=cstar+F(3,4)*(1+F(5,17)/L)
    mid1=1+cstar/2+F(3,4)*(F(1457,1666)+F(469,1666)/L+delta/L)
    assert max(mid0,mid1)<F(308,100)<final_lo
    l16,u16=log_bounds(F(8,5))
    assert 1+(F(5,17)-u16)/L>0
    assert F(1457,1666)+(F(469,1666)-F(1,17)-F(7,6)*u16)/L>0
    l43,u43=log_bounds(F(4,3));l65,u65=log_bounds(F(6,5))
    below09=c_hi+F(9,10)+(F(9,10)/L)*(F(5,17)+F(1,3)-l43)
    wide_final=1+c_hi/2+F(1457,1666)+(F(469,1666)+F(25,102)-F(7,6)*l65)/L
    assert below09<F(3096,1000)<final_lo
    assert wide_final<F(3157,1000)<final_lo
    print('Analytic constants and all affine envelope pieces verified exactly',flush=True)
    return {'absolute_ratio_lower':str(final_lo),'absolute_ratio_upper':str(final_hi)}


def profile(historical=False):
    d=json.loads((root/'python/profile_certificate.json').read_text())
    den=d['denominator'];K=d['K'];B=d['B'];R=F(d['ratio']);density=d['density_numerators']
    probs={}
    for q,h in enumerate(d['half_probabilities'],2):
        p=h+(h[-2::-1] if q%2 else h[::-1])
        assert len(p)==q and sum(p)==den and all(x>=0 for x in p)
        probs[q]=p
    # Generate the continuum decomposition independently.
    cut={F(0),F(1,2)}|{F(b,B) for b in range(1,B//2)}
    for q in range(2,K+1):
        for a in range(q):
            anchor=F(a,q-1)
            for x in (F(a,q),anchor,anchor*F(q,q+1),anchor+(1-anchor)/F(q+1)):
                if 0<x<F(1,2):cut.add(x)
    cut=sorted(cut);checks=0;nodes=0
    def knapsack(costs,values,capacity,bound):
        nonlocal nodes
        # This implementation returns the optimum up to the decision bound.
        # Costs, objective values and the fractional pruning bound are integers.
        items=[(a,b) for a,b in zip(costs,values) if a<=capacity and b>0]
        items.sort(key=lambda x:F(x[1],x[0]),reverse=True)
        frontier=[(0,capacity,0)]
        seen={}
        while frontier:
            i,left,value=frontier.pop();nodes+=1
            assert value<=bound, 'violating integer pattern'
            while i<len(items) and items[i][0]>left:i+=1
            if i==len(items):continue
            cost,profit=items[i]
            if value+left*profit//cost<=bound:continue
            key=(i,left)
            if seen.get(key,-1)>=value:continue
            seen[key]=value
            for n in range(left//cost+1):
                frontier.append((i+1,left-n*cost,value+n*profit))
    for left,right in zip(cut,cut[1:]):
        mid=(left+right)/2;b=int(B*mid)
        chosen={q:int(q*mid) for q in range(2,K+1)}
        for endpoint in (left,right):
            costs=[];p=[]
            for q in range(2,K+1):
                a=chosen[q];anchor=F(a,q-1)
                required=(1-endpoint/anchor) if mid<anchor else ((endpoint-anchor)/(1-anchor))
                costs.append(max(F(1,q+1),required));p.append(probs[q][a])
            for room,wide in ((F(1),F(0)),(F(1,2),F(1,2)),(endpoint,F(1))):
                if room<=0:continue
                scale=lcm(room.denominator,*(x.denominator for x in costs))
                icost=[int(x*scale) for x in costs]
                value=[scale*pp-density[b]*cc for pp,cc in zip(p,icost)]
                bound=(R-wide-F(density[b],den)*room)*scale*den
                knapsack(icost,value,int(room*scale)-1,bound.numerator//bound.denominator)
                checks+=1
    partition_results={}
    if historical:
        # Independently check the explicit bounding-interval families.
        variants=json.loads((root/'python/density_partitions.json').read_text())['variants']
        eta=F(1)/(F(21,20)*(1-F(16,900)))
        assert eta==F(1500,1547)
        for initial,limit in ((50,104),(35,119)):
            rows=variants[str(initial)]['classes'];required=F(1,initial)
            for row in rows:
                length=F(row['width']);assert length==required
                intervals=[(F(s),F(s)+length) for s in row['starts']]
                assert intervals and intervals[0][0]>=0 and intervals[-1][1]<=1
                assert all(a[1]<=b[0] for a,b in zip(intervals,intervals[1:]))
                total=F(0)
                for left,right in intervals:
                    # Positive overlap is checked by explicit intersection length.
                    covered=[j for j in range(B) if min(right,F(j+1,B))-max(left,F(j,B))>0]
                    total+=min(F(density[j],den) for j in covered)
                assert total==F(row['M']) and total*length>1
                required=1/total
            assert required<=F(1,900)
            additive=len(rows)+F(16*21,20*900)+1/(1-eta)
            assert additive<limit
            partition_results[str(initial)]={'classes':len(rows),'additive':str(additive)}
    print('Independent profile verification:',checks,'cases;',nodes,'nodes; ratio',R,flush=True)
    return {'ratio':str(R),'cases':checks,'nodes':nodes,'partitions':partition_results}

def equal_cells():
    """Independently check positive-length cell intersections and final constants."""
    data = json.loads((base/'profile_certificate.json').read_text())
    density = [F(x, data['denominator']) for x in data['density_numerators']]
    B = len(density)
    assert B == 16 and density == density[::-1] and min(density) > 0
    assert sum(density)/B == F(21,20)
    # Use explicit intersections rather than the primary checker's index formula.
    totals = {}
    for q in range(50,59):
        minima = [min(density[b] for b in range(B)
                      if max(F(a,q),F(b,B)) < min(F(a+1,q),F(b+1,B)))
                  for a in range(q)]
        assert minima == minima[::-1]
        totals[q] = sum(minima)
        if q >= 51: assert totals[q] >= q+1
        for minimum in minima:
            assert (q+1)*minimum/totals[q] <= minimum+F(9,500000)
    assert totals[50] == F(12749819,250000)
    assert min(totals[q]-q-1 for q in range(51,59)) == F(32741,125000)
    variation = sum(abs(a-b) for a,b in zip(density,density[1:]))
    assert variation == F(38071,20000)
    for q in range(59,401):
        assert F(21*q,20)-variation >= q+1
    assert (51/totals[50]-1)*max(density) < F(9,500000)
    assert F(data['ratio'])+F(9,500000) == F(1469308,1000000)
    eta = F(1)/(F(21,20)*(1-F(B,401)))
    assert eta == F(1604,1617)
    assert F(B*21,20*401)+1/(1-eta) == F(3243177,26065)
    assert 2*401 == 802
    print('Independent equal-cell extension and 1.469308 bound verified',flush=True)


if __name__ == '__main__':
    if sys.flags.optimize:
        raise SystemExit('Run without -O: verification assertions must remain enabled.')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--historical', action='store_true',
                        help='also check the historical bounding-interval families')
    args = parser.parse_args()
    started=time.time()
    report={'analytic':analytic(),'profiles':profile(args.historical)}
    equal_cells()
    report['seconds']=time.time()-started
    print('Independent exact audit passed',flush=True)
