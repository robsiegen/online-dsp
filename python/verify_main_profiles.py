"""Exact verification of the paper's two-rule 1.469308 algorithm.

The 48 core distributions are shared with an earlier construction. The Q
field in profile_certificate.json belongs to that historical construction;
this verifier uses Q=400 and the equal-cell extension specified below.
Only the standard library is needed. Run without -O.
"""
import argparse
import json
import sys
from fractions import Fraction as F
from functools import cmp_to_key
from math import lcm
from pathlib import Path


def load_certificate(path):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    assert data["K"] == 49 and data["B"] == 16
    assert data["denominator"] == 10**6
    assert F(data["ratio"]) == F(146929, 100000)
    first = [1131190, 1131190, 1131190, 1131190,
             1131326, 1251413, 1072640, 419861]
    assert data["density_numerators"] == first + first[::-1]
    assert len(data["half_probabilities"]) == 48
    return data


def verify_core(data):
    """Check every finite inequality in the paper's profile criterion."""
    D = data["denominator"]
    K, B = data["K"], data["B"]
    R = F(data["ratio"])
    CHARGE = data["density_numerators"]
    HALF = data["half_probabilities"]
    def expand(half,q):
        return half+half[-2::-1] if q%2 else half+half[::-1]
    P={q:expand(HALF[q-2],q) for q in range(2,K+1)}
    assert len(HALF)==K-1 and len(CHARGE)==B
    assert CHARGE==CHARGE[::-1] and min(CHARGE)>=0
    assert 20*sum(CHARGE)==21*B*D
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

    nodes=0
    def exceeds(items,capacity,threshold):
        nonlocal nodes
        items=[(c,p) for c,p in items if c<=capacity and p>0]
        def compare(a,b):
            v=a[1]*b[0]-b[1]*a[0]
            return -1 if v>0 else 1 if v<0 else 0
        items.sort(key=cmp_to_key(compare))
        memo={}
        def search(i,room,value):
            nonlocal nodes
            nodes+=1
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
    assert cases == 8519
    print("Core profile verified:", cases, "cases;", nodes, "nodes; bound", R, flush=True)
    return cases, nodes

def equal_cell_minima(q, density):
    """Return integer density minima on [a/q,(a+1)/q), for a=0,...,q-1.

    density[b] is the numerator on [b/B,(b+1)/B), where B=len(density).
    A density block is included exactly when its intersection with the
    cell has positive length. The resulting integers, divided by their
    sum, are the extension's placement probabilities.
    """
    B = len(density)
    return [min(density[B*a//q:(B*(a+1)-1)//q+1]) for a in range(q)]


def verify_extension(data):
    """Check the equal-cell extension and all displayed remainder constants."""
    Q = 400
    B = data["B"]
    D = data["denominator"]
    density = data["density_numerators"]
    c = F(21, 20)
    allowance = F(9, 500000)
    variation = F(sum(abs(a-b) for a, b in zip(density, density[1:])), D)
    assert variation == F(38071, 20000)
    assert F(sum(density), B*D) == c
    # c*q - variation >= q+1 for every q>=59: its slope is c-1>0.
    assert c > 1 and c*59-variation >= 60
    assert c*58-variation < 59

    totals = {}
    for q in range(50, Q+1):
        minima = equal_cell_minima(q, density)
        assert len(minima) == q and minima == minima[::-1] and min(minima) > 0
        total = sum(minima)
        assert sum(F(x, total) for x in minima) == 1
        totals[q] = F(total, D)
        assert totals[q] >= c*q-variation
        if q >= 51:
            assert totals[q] >= q+1
        # A category-q interval is contained in its equal cell. Its
        # probability divided by w is at most (q+1)*minima[a]/total.
        for minimum in minima:
            assert F((q+1)*minimum, total) <= F(minimum, D)+allowance

    assert totals[50] == F(12749819, 250000)
    assert min(totals[q]-q-1 for q in range(51, 59)) == F(32741, 125000)
    excess = (51/totals[50]-1)*F(max(density), D)
    assert excess == F(226505753, 12749819000000) and excess < allowance
    ratio = F(data["ratio"])+allowance
    assert ratio == F(1469308, 1000000)
    gamma = F(1, Q+1)
    eta = 1/(c*(1-B*gamma))
    assert eta == F(1604, 1617) and 0 < eta < 1
    additive = B*c*gamma+1/(1-eta)
    assert additive == F(3243177, 26065)
    assert 2*(Q+1) == 802
    print("Equal-cell extension verified:", len(totals), "categories (50 through 400)", flush=True)
    print("M_50 =", totals[50], "; excess =", excess, "<", allowance, flush=True)
    print("Verified bound: E ALG <= 1.469308 OPT + 2 sqrt(802 OPT) +", additive, flush=True)
    return ratio, additive


def main():
    if sys.flags.optimize:
        raise SystemExit("Run without -O: verification assertions must remain enabled.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate", nargs="?",
                        default=Path(__file__).with_name("profile_certificate.json"))
    args = parser.parse_args()
    data = load_certificate(args.certificate)
    verify_core(data)
    verify_extension(data)


if __name__ == "__main__":
    main()
