# GEOM-NARESSI — Explicit Fano-incidence bivector intertwiners

**Purpose.** Construct the equivariant maps from the canonical 14-dimensional balanced Fano-flag module into its bivector module.

## Canonical representation

Let P=F_2^3\\{0}, with seven Fano lines {a,b,a+b}. Let F be the 21 incident flags. Define W as the direct sum, over lines L, of the zero-sum subspace on the three flags over L. Then dim W=14 and W=V6 direct-sum V8, as in GEOM-BB-13B. G=GL(3,2) acts by transporting flags.

In the rational basis (a,b,-a-b) on each line block, write R(g) for the 14x14 action. On Lambda^2 W, its matrix is the 91x91 compound matrix R2(g), with entries R_ik R_jl - R_il R_jk.

## Six explicit maps

For each ordered wedge basis vector e_u wedge e_v and source basis vector e_s, let E_(u,v),s be the rank-one map W -> Lambda^2 W. Reynolds averaging is

 A(E) = (1/168) sum_{g in GL(3,2)} R2(g) E R(g^{-1}).

The following six seeds give a basis, with lexicographic wedge coordinates and the stated line-block basis:

| Map | wedge coordinate u | source coordinate s |
|---|---:|---:|
| A1 | 1 | 0 |
| A2 | 2 | 3 |
| A3 | 1 | 6 |
| A4 | 6 | 2 |
| A5 | 1 | 12 |
| A6 | 3 | 9 |

Each A_j is a concrete rational 91x14 matrix given by the finite Reynolds sum above. The accompanying standard-library script constructs all entries exactly and checks R2(g) A_j = A_j R(g) for all 168 elements.

## Dimension and channels

Using chi_(Lambda^2 W)(g)=(chi_W(g)^2-chi_W(g^2))/2 gives dim Hom_G(W,Lambda^2 W)=6. The six Reynolds maps are independent over Q, so they form a basis. With the canonical rational projectors P6,P8 from GEOM-BB-13B, their source restrictions have ranks 2 and 4 respectively:

 dim Hom_G(V6,Lambda^2 W)=2,   dim Hom_G(V8,Lambda^2 W)=4.

Moreover (Lambda^2 P6) A_j P6=0 for every j. Thus the previously observed obstruction Hom_G(V6,Lambda^2 V6)=0 is realized concretely: the equivariant channels require the incidence complement V8 in the bivector output.

## Status boundary

**PROVED / EXACT_CERTIFICATE:** six rational equivariant maps W -> Lambda^2 W; dimension six; 2+4 source-channel split; vanishing pure V6 -> Lambda^2 V6 restriction.

**OPEN:** identifying these bivectors with the physically selected Majorana bivectors and mapping Lambda^2 W into the specific Q6 Clifford bivector action. The 14-dimensional incidence module is not itself the six-dimensional Majorana vector module. The next step must test the mixed V6 wedge V8 and Lambda^2 V8 channels against the actual Clifford action, not an arbitrary identification.

**OPEN:** CSS chain-map equations D1 F1=F0 D1 and D2 F2=F1 D2. These maps are representation intertwiners, not yet chain maps.

Reproduce with `python certificates/geom_naressi_fano_incidence_bivector_intertwiner.py` and the matching unittest. All arithmetic is exact and uses only the Python standard library.
