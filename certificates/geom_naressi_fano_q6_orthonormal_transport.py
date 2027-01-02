#!/usr/bin/env python3
"""Exact Q(sqrt(7)) transport of the Fano V8 -> Majorana bivector intertwiner."""
from fractions import Fraction as Q
from itertools import combinations
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from certificates.geom_naressi_fano_incidence_bivector_intertwiner import (
    build, mm, tr, inv, coord_action, wedge_square, act
)

ZERO=(Q(0),Q(0)); ONE=(Q(1),Q(0)); SQ7=(Q(0),Q(1))
def add(x,y): return (x[0]+y[0],x[1]+y[1])
def neg(x): return (-x[0],-x[1])
def sub(x,y): return add(x,neg(y))
def mul(x,y): return (x[0]*y[0]+7*x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def div(x,y):
    den=y[0]*y[0]-7*y[1]*y[1]
    if not den: raise ZeroDivisionError
    return ((x[0]*y[0]-7*x[1]*y[1])/den,
            (x[1]*y[0]-x[0]*y[1])/den)
def qmat(a): return [[(Q(x),Q(0)) for x in row] for row in a]
def qmm(a,b):
    return [[sumq(mul(a[i][k],b[k][j]) for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]
def sumq(xs):
    z=ZERO
    for x in xs: z=add(z,x)
    return z
def qtr(a): return [list(x) for x in zip(*a)]
def qinv(a):
    n=len(a); z=[[x for x in a[i]]+[ONE if i==j else ZERO for j in range(n)] for i in range(n)]
    for c in range(n):
        p=next((r for r in range(c,n) if z[r][c]!=ZERO),None)
        if p is None: raise ValueError("singular Q(sqrt(7)) matrix")
        z[c],z[p]=z[p],z[c]; d=z[c][c]; z[c]=[div(x,d) for x in z[c]]
        for r in range(n):
            if r!=c and z[r][c]!=ZERO:
                d=z[r][c]; z[r]=[sub(z[r][j],mul(d,z[c][j])) for j in range(2*n)]
    return [r[n:] for r in z]
def qwedge_rect(a):
    rows=tuple(combinations(range(len(a)),2))
    cols=tuple(combinations(range(len(a[0])),2))
    return [[sub(mul(a[i][c],a[j][d]),mul(a[i][d],a[j][c]))
             for c,d in cols] for i,j in rows]
def qwedge_square(a):
    pairs=tuple(combinations(range(len(a)),2))
    return [[sub(mul(a[i][c],a[j][d]),mul(a[i][d],a[j][c]))
             for c,d in pairs] for i,j in pairs]
def qeq(a,b): return len(a)==len(b) and all(a[i][j]==b[i][j] for i in range(len(a)) for j in range(len(a[0])))
def fmt(x):
    a,b=x
    if b==0: return str(a)
    if a==0: return ("" if b==1 else "-" if b==-1 else str(b)+"*")+"sqrt(7)"
    return str(a)+(" + " if b>0 else " - ")+str(abs(b))+"*sqrt(7)"

def rho6(g):
    out=[]
    image={p:act(g,p) for p in range(1,8)}
    for i in range(1,7):
        out.append([int(image[j]==i)-int(image[7]==i) for j in range(1,7)])
    return out

def build_transport():
    r=build()
    # GEOM-BB-13C: S=I+aJ, a=(sqrt(7)-1)/6, S^T S=I+J.
    a=(Q(-1,6),Q(1,6))
    S=[[add(ONE,a) if i==j else a for j in range(6)] for i in range(6)]
    Si=qinv(S)
    T=qmat(r["T"]); U6=qmat(r["U6"]); U8=qmat(r["U8"])
    B6=qmm(qmm(S,T),U6)
    M=qmat(r["majorana_bivector_matrix"])
    MQ=qmm(qwedge_rect(B6),M)
    # The metric on W is the orthogonal direct sum of seven A2 Gram blocks.
    HW=qmat(r["GramW"])
    H8=qmm(qmm(qtr(U8),HW),U8)
    pull=qmm(qtr(MQ),MQ)
    lam=None
    for i in range(8):
        if H8[i][i]!=ZERO:
            lam=div(pull[i][i],H8[i][i]); break
    assert lam is not None
    assert qeq(pull,[[mul(lam,H8[i][j]) for j in range(8)] for i in range(8)])
    gens=tuple(tuple(tuple(int(i==j) ^ int(i==u and j==v) for j in range(3))
                     for i in range(3)) for u in range(3) for v in range(3) if u!=v)
    for g in gens:
        R=r["reps"][g]
        R6=coord_action(r["U6"],mm(R,r["U6"]))
        R8=coord_action(r["U8"],mm(R,r["U8"]))
        rg=qmat(rho6(g))
        O=qmm(qmm(S,rg),Si)
        assert qeq(qmm(O,B6),qmm(B6,qmat(R6)))
        assert qeq(qmm(qwedge_square(O),MQ),qmm(MQ,qmat(R8)))
    return {"B6":B6,"MQ":MQ,"H8":H8,"lambda":lam,"S":S,"base":r}

def main():
    r=build_transport()
    print("GEOM-NARESSI Q6 ORTHONORMAL TRANSPORT: EXACT PASS")
    print("Field: Q(sqrt(7)); S=I+((sqrt(7)-1)/6)J; S^T S=I+J.")
    print("B6=S*T*U6 transports the canonical Fano V6 basis to the orthonormal Q6 frame.")
    print("For all six GL(3,2) transvection generators:")
    print("  O(g) B6 = B6 R6(g): PASS")
    print("  Lambda^2(O(g)) M_Q = M_Q R8(g): PASS")
    print("The 15x8 Q6-frame intertwiner M_Q = Lambda^2(B6) M is:")
    for row in r["MQ"]: print("  "+"  ".join(fmt(x) for x in row))
    print("Metric compatibility: M_Q^T M_Q = lambda H8, lambda =",fmt(r["lambda"]))
    print("Thus after one positive scalar normalization, M_Q is an isometry from V8 to its 8D Majorana-bivector image.")
    print("This is an SO(6)/bivector intertwiner; it does not split the Spin double cover.")

if __name__=="__main__": main()
