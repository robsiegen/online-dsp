"""Verify the finite load inequalities using only exact rational arithmetic."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import json

def require(test, message):
    if not test:
        raise ValueError(message)

def row_cost(case, widths, masses, stage, distance, special_limit, witness):
    K, r = case["K"], Q(case["r"])
    if isinstance(witness, dict) and "groups" in witness:
        S,B = map(Q,witness["rows"])
        require(min(S,B)>=0, "Negative row count")
        used=[Q(0)]*(stage+1); short=[Q(0)]*(stage+1); D=Q(0)
        for j,number,extra in witness["groups"]:
            z=Q(number);a=list(map(Q,extra))
            require(0<=j<=stage and len(a)==stage+1-j and min([z]+a)>=0, "Group")
            require(distance>=widths[j] and 2*distance!=K+1, "Group at invalid marker")
            D+=z
            used[j]+=z;short[j]+=z+a[0]
            for i,v in enumerate(a,j): used[i]+=v
            for i in range(j,stage+1):
                slots=sum((widths[t]//widths[i])*a[t-j] for t in range(i,stage+1))
                require(slots<=z*((distance-widths[j])//widths[i]), "Group overflow")
        require(all(v<=m for v,m in zip(used,masses)) and
                all(v<=a for v,a in zip(short,special_limit)), "Group supply")
        for j,w in enumerate(widths[:stage+1]):
            left=sum((widths[t]//w)*(masses[t]-used[t]) for t in range(j,stage+1))
            require(left<=S*(K//w)+B*((distance-1)//w), "Regular overflow")
        return r*(S+B+D)-B-D
    if isinstance(witness, dict):
        ordinary, regular = map(Q, witness["rows"])
        require(min(ordinary, regular) >= 0, "Negative row count")
        used = [Q(0)] * (stage + 1)
        reserved = [Q(0)] * (stage + 1)
        special = Q(0)
        for mass, pattern in witness["patterns"]:
            mass = Q(mass)
            require(mass >= 0 and len(pattern) == stage+1 and
                    all(isinstance(a, int) and a >= 0 for a in pattern), "Invalid pattern")
            require(sum(w*a for w,a in zip(widths, pattern)) == distance, "Pattern width")
            j = next(i for i, a in enumerate(pattern) if a)
            reserved[j] += mass * pattern[j]
            special += mass
            for i, a in enumerate(pattern):
                used[i] += mass * a
        require(not special or 2*distance != K+1, "Special row at the midpoint")
        require(all(a <= b for a,b in zip(reserved, special_limit)), "Short-job supply")
        require(all(a <= b for a,b in zip(used, masses)), "Total job supply")
        for j in range(stage+1):
            p = widths[j]
            remaining = sum((widths[z]//p)*(masses[z]-used[z]) for z in range(j,stage+1))
            require(remaining <= (K//p)*ordinary + ((distance-1)//p)*regular, "Row overflow")
        return r*(ordinary + regular + special) - regular - special
    ordinary, regular, special = map(Q, witness[:3])
    assigned = list(map(Q, witness[3]))
    require(min(ordinary, regular, special) >= 0, "Negative row count")
    require(len(assigned) == stage + 1, "Wrong number of job types")
    require(all(0 <= v <= cap for v, cap in zip(assigned, special_limit)),
            "Too many specially packed jobs")
    require(not special or 2 * distance != K + 1, "Special row at the midpoint")
    for j in range(stage + 1):
        p = widths[j]
        special_slots = sum((widths[z] // p) * assigned[z] for z in range(j, stage + 1))
        other_slots = sum((widths[z] // p) * (masses[z] - assigned[z])
                          for z in range(j, stage + 1))
        require(special_slots <= (distance // p) * special, "Special rows overflow")
        require(other_slots <= (K // p) * ordinary + ((distance - 1) // p) * regular,
                "Ordinary or regular rows overflow")
    return r * (ordinary + regular + special) - regular - special

def check(case, case_details=False):
    K, r = case["K"], Q(case["r"])
    widths, masses = case["widths"], list(map(Q, case["masses"]))
    require(r > 1 and K % 2 == 1 and len(widths) == len(masses) and widths, "Grid or input dimensions")
    require(all(1 <= w <= (K+1)//4 for w in widths) and all(m > 0 for m in masses), "Invalid batch")
    require(all(b > a and b % a == 0 for a,b in zip(widths,widths[1:])), "Widths must divide")
    reserve=Q(case.get("extra_rows","0"))
    if reserve:
        require(K+1==2**(len(masses)+1) and widths==[2**i for i in range(len(masses))] and masses[-4:]==[Q(1,6),Q(3,7),Q(1),Q(1)] and all(masses[j+1]==6*masses[j] for j in range(len(masses)-4)) and reserve==masses[0]/(11*K),"Tail bound")
    bounds = []
    for h,m in enumerate(masses):
        height = max(sum((widths[z] // widths[j]) * masses[z] for z in range(j, h+1))
                     / (K // widths[j]) for j in range(h+1))
        hi = min(Q(1), 2*r*(height+reserve)/m) if case["edge_cap"] else Q(1)
        bounds.append((Q(0), hi))
    def leaf(tests, box):
        from itertools import accumulate
        diff = [[Q(0)] * (K-w+2) for w in widths]
        penalties=[Q(0)]*len(widths)
        rhs = Q(0)
        for test in tests:
            h, n, weight = test["h"], test["n"], Q(test["weight"])
            require(0 <= h < len(widths) and 1 <= n <= (K+1)//2 and weight > 0, "Invalid test")
            ids = test["types"]
            coeff = list(map(Q,test["slopes"]))
            require(len(ids)==len(set(ids))==len(coeff) and all(0<=j<=h for j in ids), "Types")
            corners=list(product((0,1), repeat=len(ids)))
            require(len(test["rows"])==len(corners), "Missing corner witness")
            intercepts=[]
            for corner,witness in zip(corners,test["rows"]):
                endpoint=[box[j][t] for j,t in zip(ids,corner)]
                limit=[Q(0)]*(h+1)
                for j,e in zip(ids,endpoint):
                    limit[j]=masses[j]*(1-e)
                cost=row_cost(case,widths,masses,h,n,limit,witness)
                intercepts.append(cost-sum(b*e for b,e in zip(coeff,endpoint)))
            rhs += weight*(max(intercepts)+r*reserve)
            for j in range(h+1):
                last=K-widths[j]
                for n0 in (n,K+1-n):
                    lo=max(0,n0-widths[j]); hi=min(last,n0-1)
                    if lo<=hi:
                        diff[j][lo]+=weight/2;diff[j][hi+1]-=weight/2
            for j,b in zip(ids,coeff): penalties[j]+=weight*b/masses[j]
        lhs=Q(0)
        for j,m in enumerate(masses):
            charges=list(accumulate(diff[j][:-1]))
            charges[0]-=penalties[j];charges[-1]-=penalties[j]
            interior=min(charges[1:-1])
            edge=min(charges[0],charges[-1])
            lhs+=masses[j]*min(e*edge+(1-e)*interior for e in box[j])
        return lhs-rhs
    def visit(node, box):
        if "tests" in node:
            margin=leaf(node["tests"],box)
            require(margin>0, "Certificate has non-positive margin")
            if case_details:
                ranges = ", ".join(f"e{j}=[{lo},{hi}]" for j,(lo,hi) in enumerate(box))
                scaled_margin = (10**6 * margin).__floor__()
                print(f"  {ranges}: {len(node['tests'])} tests, floor(10^6 * margin) = {scaled_margin}")
            return [margin], len(node["tests"])
        j=node["split_type"]; c=Q(node["split"])
        require(0<=j<len(box) and box[j][0]<c<box[j][1], "Invalid box split")
        require(len(node["children"])==2,"A branch is missing")
        results=[];total=0
        for child,pair in zip(node["children"],[(box[j][0],c),(c,box[j][1])]):
            childbox=list(box);childbox[j]=pair
            margins,count=visit(child,childbox)
            results.extend(margins);total+=count
        return results,total
    margins,tests=visit(case["certificate"],bounds)
    return min(margins),len(margins),tests

if __name__=="__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cases", action="store_true", help="print the box and scaled margin of each leaf")
    parser.add_argument("files", nargs="*", help="certificate files (by default all lower*.json)")
    args = parser.parse_args()
    files = args.files or sorted(Path(__file__).parent.glob("lower*.json"))
    require(bool(files),"No certificates found")
    for filename in files:
        case=json.loads(Path(filename).read_text())
        margin,leaves,tests=check(case, args.cases)
        print(f"{Path(filename).name}: r={case['r']}, {leaves} cases, {tests} tests, "
              f"exact minimum margin {margin} ({float(margin):.9g})")
