#!/usr/bin/env python3
"""Exact Reynolds construction of Hom_G(W, Lambda^2 W), G=GL(3,2)."""
from fractions import Fraction as Q
from itertools import combinations, product

PTS=tuple(range(1,8))
LINES=tuple(sorted({tuple(sorted((a,b,a^b))) for a,b in combinations(PTS,2)}))
FLAGS=tuple((p,li) for li,L in enumerate(LINES) for p in L)
LINE_INDEX={L:i for i,L in enumerate(LINES)}
PAIRS=tuple(combinations(range(14),2))
I3=((1,0,0),(0,1,0),(0,0,1))

def mm(a,b):
    return [[sum((a[i][k]*b[k][j] for k in range(len(b))),Q(0))
             for j in range(len(b[0]))] for i in range(len(a))]
def tr(a): return [list(x) for x in zip(*a)]
def inv(a):
    n=len(a); z=[[Q(x) for x in a[i]]+[Q(int(i==j)) for j in range(n)] for i in range(n)]
    for c in range(n):
        p=next((r for r in range(c,n) if z[r][c]),None)
        if p is None: raise ValueError("singular")
        z[c],z[p]=z[p],z[c]; d=z[c][c]; z[c]=[x/d for x in z[c]]
        for r in range(n):
            if r!=c and z[r][c]:
                d=z[r][c]; z[r]=[z[r][j]-d*z[c][j] for j in range(2*n)]
    return [r[n:] for r in z]
def rank(a):
    z=[[Q(x) for x in row] for row in a]; m=len(z); n=len(z[0]) if z else 0; r=0
    for c in range(n):
        p=next((i for i in range(r,m) if z[i][c]),None)
        if p is None: continue
        z[r],z[p]=z[p],z[r]; d=z[r][c]; z[r]=[x/d for x in z[r]]
        for i in range(m):
            if i!=r and z[i][c]:
                d=z[i][c]; z[i]=[z[i][j]-d*z[r][j] for j in range(n)]
        r+=1
        if r==m: break
    return r
def m3(a,b):
    return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(3))%2 for j in range(3)) for i in range(3))
def m3inv(a):
    for vals in product((0,1),repeat=9):
        b=tuple(tuple(vals[3*i+j] for j in range(3)) for i in range(3))
        if m3(a,b)==I3 and m3(b,a)==I3: return b
    raise ValueError("inverse missing")
def r2(a):
    z=[list(row) for row in a]; r=0
    for c in range(3):
        p=next((i for i in range(r,3) if z[i][c]),None)
        if p is None: continue
        z[r],z[p]=z[p],z[r]
        for i in range(3):
            if i!=r and z[i][c]: z[i]=[x^y for x,y in zip(z[i],z[r])]
        r+=1
    return r
GL=tuple(tuple(tuple(v[3*i+j] for j in range(3)) for i in range(3))
         for v in product((0,1),repeat=9)
         if r2(tuple(tuple(v[3*i+j] for j in range(3)) for i in range(3)))==3)
def act(g,p):
    x=tuple((p>>i)&1 for i in range(3))
    y=tuple(sum(g[i][j]*x[j] for j in range(3))%2 for i in range(3))
    return sum(y[i]<<i for i in range(3))
def Wrep(g):
    M=[[0]*14 for _ in range(14)]
    for li,L in enumerate(LINES):
        for k in range(2):
            image={act(g,L[k]):1,act(g,L[2]):-1}
            L2=tuple(sorted(act(g,p) for p in L)); lj=LINE_INDEX[L2]
            for kk,p in enumerate(L2[:2]): M[2*lj+kk][2*li+k]=image.get(p,0)
    return M
def wedge(M):
    return [[M[i][c]*M[j][d]-M[i][d]*M[j][c] for c,d in PAIRS] for i,j in PAIRS]


def wedge_square(M):
    pairs=tuple(combinations(range(len(M)),2))
    return [[M[i][a]*M[j][b]-M[i][b]*M[j][a] for a,b in pairs] for i,j in pairs]
def wedge_rect(M):
    rows=tuple(combinations(range(len(M)),2))
    cols=tuple(combinations(range(len(M[0])),2))
    return [[M[a][c]*M[b][d]-M[a][d]*M[b][c] for c,d in cols] for a,b in rows]
def pivots(a):
    z=[[Q(x) for x in row] for row in a]; m=len(z); n=len(z[0]); r=0; out=[]
    for col in range(n):
        p=next((i for i in range(r,m) if z[i][col]),None)
        if p is None: continue
        z[r],z[p]=z[p],z[r]; d=z[r][col]; z[r]=[x/d for x in z[r]]
        for i in range(m):
            if i!=r and z[i][col]:
                d=z[i][col]; z[i]=[z[i][j]-d*z[r][j] for j in range(n)]
        out.append(col); r+=1
        if r==m: break
    return tuple(out)
def coord_action(U,RU):
    pr=pivots(tr(U))
    return mm(inv([U[i] for i in pr]),[RU[i] for i in pr])

SEEDS=((1,0),(2,3),(1,6),(6,2),(1,12),(3,9))
def build():
    assert len(LINES)==7 and len(FLAGS)==21 and len(GL)==168
    reps={g:Wrep(g) for g in GL}; wedges={g:wedge(reps[g]) for g in GL}
    inverses={g:m3inv(g) for g in GL}
    maps=[]
    for u,v in SEEDS:
        A=[[Q(0) for _ in range(14)] for _ in range(91)]
        for g in GL:
            B=wedges[g]; Ri=reps[inverses[g]]
            for i in range(91):
                c=B[i][u]
                if c:
                    for j in range(14): A[i][j]+=Q(c*Ri[v][j],168)
        maps.append(A)
    char_sum=Q(0)
    for g in GL:
        ch=sum(reps[g][i][i] for i in range(14))
        ch2=sum(reps[m3(g,g)][i][i] for i in range(14))
        char_sum+=Q(ch*(ch*ch-ch2),2)
    hom_dim=char_sum/168
    # Incidence contraction in the canonical balanced line-block basis.
    B0=[[0]*14 for _ in range(21)]; fi={f:i for i,f in enumerate(FLAGS)}
    for li,L in enumerate(LINES):
        for k in range(2):
            B0[fi[(L[k],li)]][2*li+k]=1
            B0[fi[(L[2],li)]][2*li+k]=-1
    Gram=mm(tr(B0),B0)
    T=[[Q(0) for _ in range(14)] for _ in range(6)]
    for pi,p in enumerate(PTS[:6]):
        for li,L in enumerate(LINES):
            if p in L:
                for k in range(2): T[pi][2*li+k]=Q(B0[fi[(p,li)]][2*li+k])
    Gi=inv(Gram); middle=mm(mm(T,Gi),tr(T))
    Pi6=mm(mm(mm(Gi,tr(T)),inv(middle)),T)
    Pi8=[[Q(int(i==j))-Pi6[i][j] for j in range(14)] for i in range(14)]
    # Six elementary transvections generate GL(3,2), so this is a full-group check.
    gens=tuple(tuple(tuple(int(i==j) ^ int(i==a and j==b) for j in range(3))
                      for i in range(3))
                for a in range(3) for b in range(3) if a!=b)
    assert all(g in reps for g in gens)
    for A in maps:
        for g in gens:
            assert mm(wedges[g],A)==mm(A,reps[g])
    full=rank([[maps[j][i][k] for j in range(6)] for i in range(91) for k in range(14)])
    M6=[mm(A,Pi6) for A in maps]; M8=[mm(A,Pi8) for A in maps]
    rank6=rank([[M6[j][i][k] for j in range(6)] for i in range(91) for k in range(14)])
    rank8=rank([[M8[j][i][k] for j in range(6)] for i in range(91) for k in range(14)])
    Wpi=wedge(Pi6)
    pure6=[mm(mm(Wpi,A),Pi6) for A in maps]
    zero=all(not any(x for row in A for x in row) for A in pure6)
    bivmaps=[mm(mm(Wpi,A),Pi8) for A in maps]
    biv_rank=rank([[bivmaps[j][i][k] for j in range(6)]
                   for i in range(91) for k in range(14)])
    U6=[[Pi6[i][j] for j in range(6)] for i in range(14)]
    cols8=(0,1,2,3,4,6,7,8)
    U8=[[Pi8[i][j] for j in cols8] for i in range(14)]
    C6=wedge_rect(U6)
    Y=mm(bivmaps[0],U8)
    pr=pivots(tr(C6))
    Mcoord=mm(inv([C6[i] for i in pr]),[Y[i] for i in pr])
    assert mm(C6,Mcoord)==Y
    assert rank(Mcoord)==8
    gens=tuple(tuple(tuple(int(i==j) ^ int(i==a and j==b) for j in range(3))
                      for i in range(3))
                for a in range(3) for b in range(3) if a!=b)
    intertwines=True
    for g in gens:
        R=reps[g]
        R6=coord_action(U6,mm(R,U6))
        R8=coord_action(U8,mm(R,U8))
        if mm(wedge_square(R6),Mcoord)!=mm(Mcoord,R8):
            intertwines=False
    assert intertwines
    return dict(hom_dim=hom_dim,full_rank=full,domain_V6_rank=rank6,
                domain_V8_rank=rank8,restriction_V6_to_wedge2V6_zero=zero,
                V8_to_wedge2V6_hom_rank=biv_rank,
                V8_to_wedge2V6_injective_rank=rank(Mcoord),
                V8_to_wedge2V6_intertwines=intertwines,
                majorana_bivector_matrix=Mcoord,
                map_nonzero_counts=[sum(x!=0 for row in A for x in row) for A in maps],
                maps=maps,Pi6=Pi6,Pi8=Pi8,U6=U6,U8=U8,T=T,reps=reps,GramW=[[Q(2) if i//2==j//2 and i%2==j%2 else Q(1) if i//2==j//2 else Q(0) for j in range(14)] for i in range(14)])
def main():
    r=build()
    assert (r["hom_dim"],r["full_rank"],r["domain_V6_rank"],r["domain_V8_rank"])==(6,6,2,4)
    assert r["restriction_V6_to_wedge2V6_zero"]
    assert r["V8_to_wedge2V6_hom_rank"]==1
    assert r["V8_to_wedge2V6_injective_rank"]==8
    assert r["V8_to_wedge2V6_intertwines"]
    print("GEOM-NARESSI FANO-INCIDENCE BIVECTOR INTERTWINER: EXACT PASS")
    print("G=GL(3,2), |G|=168; dim W=14; dim Lambda^2(W)=91")
    print("dim Hom_G(W,Lambda^2 W)=6; six Reynolds maps independent and equivariant")
    print("source channels: V6 -> Lambda^2(W) rank 2; V8 -> Lambda^2(W) rank 4")
    print("pure V6 -> Lambda^2(V6) restriction: identically zero")
    print("V8 -> Lambda^2(V6): unique nonzero channel, rank 8; exact intertwiner PASS")
    print("15x8 Majorana-bivector coordinate matrix:")
    for row in r["majorana_bivector_matrix"]:
        print("  "+" ".join(str(x) for x in row))
    print("nonzero entries in six 91x14 maps:",r["map_nonzero_counts"])
    print("seed pairs (wedge-coordinate, source-coordinate):",SEEDS)
if __name__=="__main__": main()
