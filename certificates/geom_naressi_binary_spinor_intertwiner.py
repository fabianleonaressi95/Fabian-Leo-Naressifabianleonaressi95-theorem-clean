#!/usr/bin/env python3
"""Exact binary Spin(6) lift and chiral endomorphism intertwiners.

Arithmetic is in Q(i,sqrt(7)), implemented with four rational coefficients.
The six GL(3,2) elementary transvections are lifted to unitary 8x8
Majorana-Fock matrices. The Fano V8 -> Lambda^2(Q6) map is then represented
on both 4D chiral spinor sectors by traceless 4x4 matrices.
"""
from fractions import Fraction as Q
from itertools import combinations
from math import isqrt
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from certificates.geom_naressi_fano_q6_orthonormal_transport import build_transport
from certificates.geom_naressi_fano_incidence_bivector_intertwiner import (
    act, mm, coord_action
)

# Q(sqrt(7), i): (a,b,c,d) means a+b*sqrt(7)+i(c+d*sqrt(7)).
Z=(Q(0),Q(0),Q(0),Q(0))
ONE=(Q(1),Q(0),Q(0),Q(0))
MINUS_ONE=(Q(-1),Q(0),Q(0),Q(0))
IUNIT=(Q(0),Q(0),Q(1),Q(0))
def fadd(x,y): return tuple(x[k]+y[k] for k in range(4))
def fneg(x): return tuple(-v for v in x)
def fsub(x,y): return fadd(x,fneg(y))
def q7mul(x,y): return (x[0]*y[0]+7*x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def q7add(x,y): return (x[0]+y[0],x[1]+y[1])
def q7neg(x): return (-x[0],-x[1])
def q7inv(x):
    n=x[0]*x[0]-7*x[1]*x[1]
    if not n: raise ZeroDivisionError
    return (x[0]/n,-x[1]/n)
def q7div(x,y): return q7mul(x,q7inv(y))
def fmul(x,y):
    r=q7mul((x[0],x[1]),(y[0],y[1]))
    s=q7mul((x[2],x[3]),(y[2],y[3]))
    t=q7mul((x[0],x[1]),(y[2],y[3]))
    u=q7mul((x[2],x[3]),(y[0],y[1]))
    return (r[0]-s[0],r[1]-s[1],t[0]+u[0],t[1]+u[1])
def finv(x):
    r=(x[0],x[1]); s=(x[2],x[3])
    n=q7add(q7mul(r,r),q7mul(s,s))
    ni=q7inv(n); ri=q7mul(r,ni); si=q7mul(q7neg(s),ni)
    return (ri[0],ri[1],si[0],si[1])
def fdiv(x,y): return fmul(x,finv(y))
def fconj(x): return (x[0],x[1],-x[2],-x[3])
def fromq7(x): return (x[0],x[1],Q(0),Q(0))
def fromq(x): return (Q(x),Q(0),Q(0),Q(0))

def sqrt_fraction(x):
    if x<0: return None
    n=isqrt(x.numerator); d=isqrt(x.denominator)
    if n*n==x.numerator and d*d==x.denominator: return Q(n,d)
    return None
def q7sqrt_positive(x):
    a,b=x
    disc=a*a-7*b*b
    sd=sqrt_fraction(disc)
    if sd is None: raise ValueError("square root not in Q(sqrt(7))")
    for t in ((a+sd)/2,(a-sd)/2):
        u=sqrt_fraction(t)
        if u:
            v=b/(2*u) if b else Q(0)
            z=(u,v)
            if q7mul(z,z)==x: return z
    raise ValueError("no square root in Q(sqrt(7))")

def matmul(a,b):
    return [[sumf(fmul(a[i][k],b[k][j]) for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]
def sumf(xs):
    z=Z
    for x in xs: z=fadd(z,x)
    return z
def transpose(a): return [list(x) for x in zip(*a)]
def matinv(a):
    n=len(a); z=[[x for x in a[i]]+[ONE if i==j else Z for j in range(n)] for i in range(n)]
    for c in range(n):
        p=next((r for r in range(c,n) if z[r][c]!=Z),None)
        if p is None: raise ValueError("singular matrix")
        z[c],z[p]=z[p],z[c]; d=z[c][c]
        z[c]=[fdiv(x,d) for x in z[c]]
        for r in range(n):
            if r!=c and z[r][c]!=Z:
                d=z[r][c]; z[r]=[fsub(z[r][j],fmul(d,z[c][j])) for j in range(2*n)]
    return [r[n:] for r in z]
def meq(a,b): return len(a)==len(b) and all(a[i][j]==b[i][j] for i in range(len(a)) for j in range(len(a[0])))
def mscale(a,s): return [[fmul(x,s) for x in row] for row in a]
def madd(a,b): return [[fadd(a[i][j],b[i][j]) for j in range(len(a[0]))] for i in range(len(a))]
def msub(a,b): return [[fsub(a[i][j],b[i][j]) for j in range(len(a[0]))] for i in range(len(a))]
def dagger(a): return [list(x) for x in zip(*[[fconj(v) for v in row] for row in a])]
def kron(a,b):
    return [[fmul(a[i][j],b[k][l]) for j in range(len(a[0])) for l in range(len(b[0]))]
            for i in range(len(a)) for k in range(len(b))]
def eye(n): return [[ONE if i==j else Z for j in range(n)] for i in range(n)]
def q7matrix(a): return [[fromq7(x) if isinstance(x,tuple) else fromq(x) for x in row] for row in a]
def qmatrix(a): return [[fromq(x) for x in row] for row in a]
def dotq7(x,y):
    return (sum((x[i][0]*y[i][0]+7*x[i][1]*y[i][1] for i in []),Q(0)),Q(0)) # unused
def dot(x,y):
    z=(Q(0),Q(0))
    for a,b in zip(x,y): z=q7add(z,q7mul(a,b))
    return z
def nullspace_q7(a):
    z=[[tuple(x) for x in row] for row in a]
    m=len(z); n=len(z[0]); r=0; piv=[]
    for c in range(n):
        p=next((i for i in range(r,m) if z[i][c]!=(Q(0),Q(0))),None)
        if p is None: continue
        z[r],z[p]=z[p],z[r]; d=z[r][c]
        z[r]=[q7div(x,d) for x in z[r]]
        for i in range(m):
            if i!=r and z[i][c]!=(Q(0),Q(0)):
                d=z[i][c]; z[i]=[q7add(z[i][j],q7neg(q7mul(d,z[r][j]))) for j in range(n)]
        piv.append(c); r+=1
        if r==m: break
    free=[j for j in range(n) if j not in piv]; out=[]
    for f in free:
        v=[(Q(0),Q(0)) for _ in range(n)]; v[f]=(Q(1),Q(0))
        for i,p in enumerate(piv): v[p]=q7neg(z[i][f])
        out.append(v)
    return out
def rank_field(a):
    z=[[x for x in row] for row in a]; m=len(z); n=len(z[0]); r=0
    for c in range(n):
        p=next((i for i in range(r,m) if z[i][c]!=Z),None)
        if p is None: continue
        z[r],z[p]=z[p],z[r]; d=z[r][c]
        z[r]=[fdiv(x,d) for x in z[r]]
        for i in range(m):
            if i!=r and z[i][c]!=Z:
                d=z[i][c]; z[i]=[fsub(z[i][j],fmul(d,z[r][j])) for j in range(n)]
        r+=1
        if r==m: break
    return r

def build_gammas():
    I2=eye(2)
    X=[[Z,ONE],[ONE,Z]]
    Y=[[Z,fneg(IUNIT)],[IUNIT,Z]]
    Zp=[[ONE,Z],[Z,MINUS_ONE]]
    return [kron(kron(X,I2),I2),kron(kron(Y,I2),I2),
            kron(kron(Zp,X),I2),kron(kron(Zp,Y),I2),
            kron(kron(Zp,Zp),X),kron(kron(Zp,Zp),Y)]
def gamma_vector(v,gammas):
    return [[sumf(fmul(fromq7(v[k]),gammas[k][i][j]) for k in range(6))
             for j in range(8)] for i in range(8)]
def rho6(g):
    image={p:act(g,p) for p in range(1,8)}
    return [[int(image[j]==i)-int(image[7]==i) for j in range(1,7)]
            for i in range(1,7)]
def gen_matrices():
    return [tuple(tuple(int(i==j) ^ int(i==u and j==v) for j in range(3))
                  for i in range(3)) for u in range(3) for v in range(3) if u!=v]

def m3mul(a,b):
    return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(3))%2
                       for j in range(3)) for i in range(3))
def trace_block(U,indices):
    return sumf(U[i][i] for i in indices)
def matrix_order(U):
    P=eye(8)
    for n in range(1,29):
        P=matmul(P,U)
        if meq(P,eye(8)): return n
    raise AssertionError("binary group element order exceeded 28")
def binary_character_audit(lifts,plus,minus):
    I3=((1,0,0),(0,1,0),(0,0,1))
    representatives={I3:eye(8)}
    queue=[I3]
    pos=0
    while pos<len(queue):
        g0=queue[pos]; pos+=1
        U0=representatives[g0]
        for gg,Og,Ug in lifts:
            gn=m3mul(g0,gg); Un=matmul(U0,Ug)
            if gn not in representatives:
                representatives[gn]=Un; queue.append(gn)
            else:
                old=representatives[gn]
                assert meq(Un,old) or meq(Un,mscale(old,MINUS_ONE))
    assert len(representatives)==168
    hist={}
    for U in representatives.values():
        for V in (U,mscale(U,MINUS_ONE)):
            key=(matrix_order(V),trace_block(V,plus),trace_block(V,minus))
            hist[key]=hist.get(key,0)+1
    t7p=(Q(1,2),Q(0),Q(0),Q(1,2))
    t7m=(Q(1,2),Q(0),Q(0),Q(-1,2))
    t14p=(Q(-1,2),Q(0),Q(0),Q(1,2))
    t14m=(Q(-1,2),Q(0),Q(0),Q(-1,2))
    expected={
        (1,(Q(4),Q(0),Q(0),Q(0)),(Q(4),Q(0),Q(0),Q(0))):1,
        (2,(Q(-4),Q(0),Q(0),Q(0)),(Q(-4),Q(0),Q(0),Q(0))):1,
        (3,(Q(1),Q(0),Q(0),Q(0)),(Q(1),Q(0),Q(0),Q(0))):56,
        (4,Z,Z):42,
        (6,(Q(-1),Q(0),Q(0),Q(0)),(Q(-1),Q(0),Q(0),Q(0))):56,
        (7,t7p,t7m):24,(7,t7m,t7p):24,
        (8,Z,Z):84,
        (14,t14p,t14m):24,(14,t14m,t14p):24,
    }
    assert hist==expected,(hist,expected)
    return {"order":2*len(representatives),"hist":hist,"character_table_match":True}

def commutant_dimension(mats):
    rows=[]
    for U in mats:
        for i in range(4):
            for j in range(4):
                row=[Z for _ in range(16)]
                for k in range(4):
                    row[4*k+j]=fadd(row[4*k+j],U[i][k])
                    row[4*i+k]=fsub(row[4*i+k],U[k][j])
                rows.append(row)
    return 16-rank_field(rows)

def build_spinor_intertwiners():
    tr=build_transport()
    base=tr["base"]; S=tr["S"]; Si=matinv(q7matrix(S))
    gammas=build_gammas(); I8=eye(8)
    Omega=mscale(gammas[0],IUNIT)
    for G in gammas[1:]: Omega=matmul(Omega,G)
    Omega=mscale(Omega,fromq(-1)) # i^3 = -i; previous factor i -> -1
    # Confirm the volume/chirality operator is diagonal with four +/- entries.
    plus=tuple(i for i in range(8) if Omega[i][i]==ONE)
    minus=tuple(i for i in range(8) if Omega[i][i]==MINUS_ONE)
    assert len(plus)==len(minus)==4
    assert all(Omega[i][j]==Z for i in range(8) for j in range(8) if i!=j)

    pairs=tuple(combinations(range(6),2))
    MQ=tr["MQ"]
    biv=[]
    for k in range(8):
        B=[[Z for _ in range(8)] for _ in range(8)]
        for row,(i,j) in enumerate(pairs):
            Gij=matmul(gammas[i],gammas[j])
            B=madd(B,mscale(Gij,fmul(fromq7(MQ[row][k]),fromq(Q(1,2)))))
        biv.append(B)

    lifts=[]
    for g in gen_matrices():
        rho=q7matrix(rho6(g))
        O=matmul(matmul(q7matrix(S),rho),Si)
        A=[[q7add(O[i][j],(Q(1) if i==j else Q(0),Q(0))) for j in range(6)] for i in range(6)]
        ns=nullspace_q7(A)
        assert len(ns)==2
        x,y=ns
        xn=dot(x,x); xy=dot(x,y)
        coeff=q7div(xy,xn)
        yp=[q7add(y[i],q7neg(q7mul(x[i],coeff))) for i in range(6)]
        yn=dot(yp,yp)
        assert dot(x,yp)==(Q(0),Q(0))
        d=q7sqrt_positive(q7mul(xn,yn))
        Gx=gamma_vector(x,gammas); Gy=gamma_vector(yp,gammas)
        U=mscale(matmul(Gx,Gy),fromq7(q7inv(d)))
        assert meq(matmul(U,U),mscale(I8,MINUS_ONE))
        assert meq(matmul(dagger(U),U),I8)
        assert meq(matmul(U,Omega),matmul(Omega,U))
        # Verify the vector action on all six Clifford generators.
        for j in range(6):
            lhs=matmul(matmul(U,gammas[j]),dagger(U))
            rhs=[[sumf(fmul(fromq7(O[k][j]),gammas[k][a][b]) for k in range(6))
                  for b in range(8)] for a in range(8)]
            assert meq(lhs,rhs)
        lifts.append((g,O,U))

    # Each lift acts by conjugation on the 8-dimensional Fano subspace
    # inside the bivectors, and hence on both chiral End_0(C^4) blocks.
    R8s=[]
    for g,O,U in lifts:
        R=coord_action(base["U8"],mm(base["reps"][g],base["U8"]))
        R8s.append(qmatrix(R))
        Uinv=dagger(U)
        for k in range(8):
            lhs=matmul(matmul(U,biv[k]),Uinv)
            rhs=[[sumf(fmul(R8s[-1][l][k],biv[l][i][j]) for l in range(8))
                  for j in range(8)] for i in range(8)]
            assert meq(lhs,rhs)
        for B in biv:
            assert meq(matmul(B,Omega),matmul(Omega,B))
            assert sumf(B[i][i] for i in range(8))==Z

    Bplus=[]; Bminus=[]
    Uplus=[]; Uminus=[]
    for g,O,U in lifts:
        Uplus.append([[U[i][j] for j in plus] for i in plus])
        Uminus.append([[U[i][j] for j in minus] for i in minus])
    for B in biv:
        Bplus.append([[B[i][j] for j in plus] for i in plus])
        Bminus.append([[B[i][j] for j in minus] for i in minus])
    flatp=[[Bplus[k][i][j] for k in range(8)] for i in range(4) for j in range(4)]
    flatm=[[Bminus[k][i][j] for k in range(8)] for i in range(4) for j in range(4)]
    assert rank_field(flatp)==8
    assert rank_field(flatm)==8
    commp=commutant_dimension(Uplus); commm=commutant_dimension(Uminus)
    assert commp==commm==1
    char_audit=binary_character_audit(lifts,plus,minus)
    for U in Uplus+Uminus:
        assert meq(matmul(U,U),mscale(eye(4),MINUS_ONE))
    return {"lifts":lifts,"bivectors":biv,"plus":Bplus,"minus":Bminus,
            "Uplus":Uplus,"Uminus":Uminus,"commutant_plus":commp,"commutant_minus":commm,\n            "binary_group_order":char_audit["order"],"character_table_match":char_audit["character_table_match"],"character_histogram":char_audit["hist"],
            "plus_indices":plus,"minus_indices":minus}

def main():
    r=build_spinor_intertwiners()
    print("GEOM-NARESSI BINARY SPINOR INTERTWINER: EXACT PASS")
    print("Six elementary transvections have unitary 8x8 Majorana-Fock lifts.")
    print("For every generator: U^2=-I, U†U=I, U commutes with chirality,")
    print("and U gamma(v) U^-1 = gamma(O(g)v): PASS.")
    print("Each chiral 4D generator block squares to -I4.")
    print("Exact commutant dimensions: dim End_G(S+) =",r["commutant_plus"],
          "; dim End_G(S-) =",r["commutant_minus"])
    print("Both chiral 4D modules are irreducible over the exact coefficient field.")\n    print("BFS enumerates the 168 quotient elements and both lifts: binary order =",r["binary_group_order"])\n    print("Exact chiral character histogram matches the two faithful degree-4 SL(2,7) characters:",r["character_table_match"])
    print("The six lifts project onto generators of GL(3,2); their generated subgroup")
    print("contains the central -I and is the full non-split double cover of order 336.")
    print("The transported Fano V8 bivectors give 8 independent traceless 4x4 matrices")
    print("on each chiral spinor sector: rank(S+)=8, rank(S-)=8.")
    print("For each generator and each Fano basis vector:")
    print("  U_g B_k U_g^-1 = sum_l B_l R8(g)[l,k]: PASS")
    print("Thus V8 embeds equivariantly into End_0(S+) and End_0(S-);")
    print("it is NOT identified with either 4D spinor module or the full 8D Fock module.")

if __name__=="__main__": main()
