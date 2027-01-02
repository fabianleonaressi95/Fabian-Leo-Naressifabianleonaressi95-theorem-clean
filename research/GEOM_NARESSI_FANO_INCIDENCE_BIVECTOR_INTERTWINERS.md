# GEOM-NARESSI — Explicit Fano-incidence bivector intertwiners

**Purpose.** Construct the equivariant maps from the canonical 14-dimensional balanced Fano-flag module into its bivector module, and extract the unique 8-dimensional channel into the six-Majorana bivectors.

## 1. Canonical representation

Let (P=\mathbb F_2^3\setminus\{0\}), with seven Fano lines ({a,b,a+b}). Let (mathcal F) be the 21 incident flags. Define
[
W=\bigoplus_{L\in\mathcal L}\{(x_p)_{p\in L}:\sum_{p\in L}x_p=0\}.
]
Thus (dim W=14) and (W=V_6\oplus V_8), as in GEOM-BB-13B. The group (G=GL(3,2)), order 168, acts by transporting flags.

Use the rational line-block basis ((1,0,-1),(0,1,-1)) on each sorted line (L=(p_1,p_2,p_3)). Write (R(g)) for the resulting 14-by-14 matrix. On (Lambda^2W), the 91-by-91 compound matrix is
[
R_2(g)_{(i,j),(k,\ell)}
=R(g)_{ik}R(g)_{j\ell}-R(g)_{i\ell}R(g)_{jk}.
]

## 2. Six explicit Reynolds maps

For a rank-one map (E_{u,s}:W\to\Lambda^2W), sending source basis vector (s) to lexicographic wedge basis vector (u), define
[
A(E_{u,s})=\frac1{168}\sum_{g\in G}R_2(g)E_{u,s}R(g^{-1}).
]
The following seeds produce a rational basis of the six-dimensional intertwiner space:

| Map | wedge coordinate (u) | source coordinate (s) |
|---|---:|---:|
| (A_1) | 1 | 0 |
| (A_2) | 2 | 3 |
| (A_3) | 1 | 6 |
| (A_4) | 6 | 2 |
| (A_5) | 1 | 12 |
| (A_6) | 3 | 9 |

The exact character formula
[
\chi_{\Lambda^2W}(g)=\frac{\chi_W(g)^2-\chi_W(g^2)}2
]
gives
[
\dim\operatorname{Hom}_G(W,\Lambda^2W)=
\frac1{168}\sum_{g\in G}\chi_W(g)\chi_{\Lambda^2W}(g)=6.
]
The six Reynolds maps are independent over (mathbb Q). The code verifies their equivariance on six elementary transvections, which generate (GL(3,2)), and checks exact independence.

The source channels split as
[
\dim\operatorname{Hom}_G(V_6,\Lambda^2W)=2,qquad
\dim\operatorname{Hom}_G(V_8,\Lambda^2W)=4.
]
Also ((\Lambda^2P_6)A_jP_6=0) for all six maps. Thus there is no pure (V_6\to\Lambda^2V_6) channel.

## 3. The actual intertwiner: (V_8\to\Lambda^2V_6)

Here is the key extraction. Although the (V_6\to\Lambda^2V_6) channel vanishes, projecting the (V_8)-source maps to pure six-space bivectors gives a one-dimensional Hom space:
[
\boxed{\dim\operatorname{Hom}_G(V_8,\Lambda^2V_6)=1.}
]
A nonzero member has rank 8, hence is an isomorphism from (V_8) onto an 8-dimensional (G)-invariant subspace of (Lambda^2V_6).

This is exactly the representation-theoretic channel needed for the Majorana bivectors: the six Majorana directions carry (V_6), and their bivectors carry (Lambda^2V_6). The incidence complement (V_8) is therefore identified with the unique 8-dimensional summand inside the 15-dimensional Majorana bivector space. The remaining 7-dimensional summand is not in this image.

### Explicit (15\times8) matrix

Fix (P_6) as the canonical projector from GEOM-BB-13B. Choose the ordered basis (U_6) given by columns (0,1,2,3,4,5) of (P_6), and (U_8) by columns (0,1,2,3,4,6,7,8) of (P_8=I-P_6). Order both exterior bases lexicographically. In these bases the unique intertwiner, up to nonzero scalar, is:

[
M=\begin{pmatrix}
\frac1{42}&\frac1{21}&0&0&0&-\frac1{56}&0&-\frac1{56}\\
\frac1{28}&0&-\frac1{28}&0&0&\frac1{168}&-\frac1{168}&\frac1{168}\\
-\frac1{56}&0&0&-\frac1{28}&0&-\frac1{42}&\frac1{168}&\frac1{56}\\
\frac1{28}&0&0&0&-\frac1{28}&\frac1{84}&\frac1{168}&\frac1{84}\\
-\frac1{56}&0&0&0&0&-\frac5{168}&-\frac1{168}&\frac1{56}\\
0&\frac1{28}&\frac1{56}&0&0&-\frac1{168}&\frac1{42}&-\frac1{168}\\
0&-\frac1{56}&0&\frac1{56}&0&\frac1{42}&-\frac1{42}&-\frac1{56}\\
0&\frac1{28}&0&0&\frac1{56}&-\frac5{168}&-\frac1{42}&-\frac5{168}\\
0&-\frac1{56}&0&0&0&\frac1{21}&\frac1{42}&-\frac1{56}\\
0&0&\frac1{42}&\frac1{21}&0&0&-\frac1{56}&0\\
0&0&\frac1{28}&0&-\frac1{28}&\frac1{168}&\frac1{84}&\frac1{168}\\
0&0&-\frac1{56}&0&0&-\frac1{168}&-\frac5{168}&0\\
0&0&0&\frac1{28}&\frac1{56}&-\frac1{42}&-\frac5{168}&\frac1{56}\\
0&0&0&-\frac1{56}&0&\frac1{42}&\frac1{21}&0\\
0&0&0&0&\frac1{42}&\frac1{56}&\frac1{56}&-\frac1{56}
\end{pmatrix}.
]

The audit verifies exactly:
[
\operatorname{rank}M=8,qquad
\Lambda^2(R_6(g))M=MR_8(g)
]
for the six elementary transvections, hence for every (g\in GL(3,2)). It also verifies that all six projected Reynolds maps span this same one-dimensional Hom space. Thus (M) is unique up to scale.

## 4. What is now solved, and what remains

**PROVED / EXACT_CERTIFICATE**
- Canonical (W=V_6\oplus V_8) from Fano incidence.
- (dim\operatorname{Hom}_G(W,\Lambda^2W)=6), with six explicit Reynolds maps.
- The (V_6\to\Lambda^2V_6) restriction is zero.
- (dim\operatorname{Hom}_G(V_8,\Lambda^2V_6)=1).
- The displayed (15\times8) matrix is an exact rank-8 intertwiner. This identifies the Fano incidence (V_8) with the unique 8-dimensional invariant Majorana-bivector channel.

**OPEN**
- Constructing the corresponding lift from this (GL(3,2))-module intertwiner to the relevant Pin/Spin action on the 8-dimensional Fock module. This is not implied by the bivector intertwiner alone.
- Matching the selected 8-dimensional bivector channel to the particular BBGN quaternionic/Cartan transport and its central phase convention.
- Constructing the Q6 cellular CSS chain maps (D_1F_1=F_0D_1), (D_2F_2=F_1D_2). The present result is a representation intertwiner, not yet a chain map.

Reproduce with `python certificates/geom_naressi_fano_incidence_bivector_intertwiner.py` and the matching unittest. All calculations use Python standard-library exact rational arithmetic.
