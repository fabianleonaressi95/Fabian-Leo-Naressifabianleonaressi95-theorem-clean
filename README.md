# BBGN Research Dossiers

Research archive for the **Baldi–Borgi–Guadagnuolo–Naressi (BBGN)** mathematical programme.

The repository collects, organizes, and audits research dossiers concerning the mathematical constructions and published work of Mauro Maria Baldi, Alessio Borgi, and Francesco Maria Guadagnuolo, together with the collaborative developments explicitly belonging to the BBGN programme.

## Scope

- Discrete and combinatorial geometry
- Fano geometry and incidence structures
- The heptagonal bipyramid (B7) and its sheaf constructions
- Bochner–Weitzenböck theory
- BGTD and Cartan connections
- Torsion, curvature, and holonomy
- Q6 constructions when they form part of a documented BBGN dossier
- Exploratory radial/transverse Q6 coordinates, finite Walsh-sector decomposition, and exact inertia criteria
- Spectral and cohomological analysis
- Reproducible computational certificates and audits
- Research notes, references, and correspondence relevant to these dossiers

The separate inertia project was **not part of the initial dossier import**. The CRR-6 notes prove a conditional four-sector Walsh decomposition for Q6 operators with the required radial-translation symmetry, while the separate 1720/1712-dimensional Freudenthal sheaf matrices are non-CRR-6 and are now audited and linked to PR #16/PR #17 in `dossiers/bridges/BRIDGE_01_square_freudenthal_chain_map.md` (with `EXACT_CERTIFICATE` inertia `[7, 6, 6, 7]`).

## Oriented projective frame and the six-bit Q6 model

The projective-geometric programme uses three oriented Cartesian axes, not two:

- (X): East–West;
- (Y): North–South;
- (Z): Zenith–Nadir.

These are three unoriented coordinate axes, each equipped with a pair of opposite oriented directions. In particular, Zenith and Nadir are the two directions of the (Z)-axis; neither is an additional fourth axis.

The Q6 state is organized as two ordered three-bit channels over the same (X,Y,Z) coordinate frame:
```math
V=\mathbb F_2^3\oplus\mathbb F_2^3,\qquad
q=(l_X,l_Y,l_Z\mid r_X,r_Y,r_Z).
```
The left channel is (L=(l_X,l_Y,l_Z)), and the right channel is (R=(r_X,r_Y,r_Z)). Thus the six bits are not an unrelated six-dimensional label: they are the binary coordinates of two channel copies of the three-axis frame.

For a bit $b\in\mathbb F_2$, the sign lift is $\epsilon(b)=(-1)^b$. It gives two signed triples
```math
\epsilon(L)=( (-1)^{l_X},(-1)^{l_Y},(-1)^{l_Z}),\quad
\epsilon(R)=( (-1)^{r_X},(-1)^{r_Y},(-1)^{r_Z}),
```
and hence a vertex of the six-dimensional sign cube $\{\pm1\}^6$. The global bit-complement
(J(q)=q+(1,1,1\mid1,1,1)) acts on the sign lift by the antipodal map (x\mapsto -x).

The binary state space has the exact sector decomposition
```math
64=1+7+7+49:
```
((L,R)=(0,0)), (L\ne0,R=0), (L=0,R\ne0), and (L\ne0,R\ne0), respectively. Each nonzero three-bit vector is a point of the corresponding binary Fano plane. This identifies the two seven-element sectors with the left and right Fano point sets and the 49-element sector with their Cartesian product. Fano incidence is binary incidence data; it must not be called an oriented real incidence structure without a separate orientability construction.

**Basis dependence matters.** The labels (X,Y,Z) specify an ordered basis in each $\mathbb F_2^3$. The full action of $GL(3,2)$ changes that basis, so an arbitrary element of $GL(3,2)$ need not preserve the three named coordinate-axis labels individually. Any claimed geometric covariance must state whether it is covariance of the abstract Fano vector space or preservation of the chosen oriented Cartesian frame.

The previously discussed reduction (64\to60), described informally as removing a null-axis contribution, is **OPEN** until the four removed states, the map defining the reduction, and its compatibility with antipodal symmetry and Fano incidence are specified explicitly. The binary zero vector is not automatically a projective point at infinity, and the 60-state set must not be presented as established merely from the count.

Evidence status for this bridge:
- **EXACT**: the vector-space decomposition, the (1+7+7+49) partition, the sign-cube lift, and the antipodal action follow directly from the definitions.
- **CONDITIONAL/OPEN**: interpretation as an oriented projective geometry, the geometric meaning of the two channels, the (64\to60) reduction, and compatibility with the B7/BBGN transport and torsion constructions require additional maps and proofs.

## Dossier index

| ID | Dossier | Status |
|---|---|---|
| D01–D20 | Historical technical dossier series: B7, BGTD/Cartan, Q6 torsion, and associated audits | Imported; see `dossiers/original-series/` |
| D21 | Fano fibration of B7; incidence data associated with D = {0, 1, 3} | Imported; full map remains OPEN |
| BRIDGE-01 | Audit & bridge PR #12 ↔ PR #16 ↔ PR #17 (Freudenthal 240 squares, SE(3;Q) Cartan holonomy, cochain map, Schur complement, `[7,6,6,7]` exact inertia) | `EXACT_CERTIFICATE` (with explicit `OPEN` limits documented) |
| BRIDGE-02 | Antipodal $J$-symmetry ($564\oplus 564$), $(H(\varepsilon), \mathcal{F}_{\text{vec}})$ anisotropy, and $Q_6$/hexagram correspondence | `CONJECTURAL_BRIDGE` (`[J, M_vec]=0` `EXACT_CERTIFICATE`; causal hexagram link `OPEN`) |
| BRIDGE-03 | Historical first diagonal-code experiments; superseded by BRIDGE-03A | Historical only; earlier universal claims withdrawn |
| BRIDGE-03 | Diagonal-coherent codes (Kim 2026) on $Q_6$ and $\mathbb{F}_3$ (`EQC-1`): $q=3$ (`[8,5,3]_3`), $d=4$ (`[8,4,4]_2`), $k=3$ (`[9,4,3]_2`) | `CLOSED` (`PROVED` + `EXACT_CERTIFICATE` for $q$-ary $d=3$, $d=4$, $k\ge 3$; $d\ge 5$ `OPEN`) |
| BRIDGE-03A | Q6/Fano diagonal coding: dimension-optimal $[14,6,5]_2$ for Kim 6.30 $(m=7)$; threefold line spreads and Fano obstruction for 6.31; q-ary projective-star theorem and ternary obstruction for 6.32. Axis-first lift: [three axes to seven Fano pairs](dossiers/bridges/AXIS_FIRST_FANO_LIFT_TO_KIM_M7.md). | `PROVED` + `EXACT_CERTIFICATE` for stated finite cases; general $d\ge5$, arbitrary $s$, q-ary $d\ge4$ `OPEN` |
| BRIDGE-04 | Exact $J$-odd ($564\times 564$) critical-mode crossing certification (`A_left` `(563,1,0)` $\to$ `A_right` `(564,0,0)`), simplicity & isolation ($\lambda_2 > 0.0263$) | `CLOSED` (`EXACT_CERTIFICATE` + `PROVED` isolation; Hellmann–Feynman `NUMERIC`) |
| T105-REFORM | T105 discrete mixed-gauge coupling on $Q_6$ ($S^1(\mathbb{Q})$, 144 mixed plaquettes, coupled $\mathcal{L}$, Kirchhoff recovery) | `EXACT_CERTIFICATE` + `PROVED` ($\kappa$-inertia link `OPEN`) |
| GEOM-01–06 | Unified architecture: oriented Cartesian projective frame $\to Q_6$ $\to$ connection $\to$ XYZ block Gershgorin $\to$ inertia | `EXACT_CERTIFICATE` (`GEOM-02/03/05/06/07/08/09/10`), `NUMERIC` (`GEOM-04`), `CONDITIONAL`/`OPEN` (`GEOM-01`) |
| GEOM-11 | Foundational synthesis theorems: exact `[7,6,6,7]` = `0 + [6,6,6,6] (J-even) + [1,0,0,1] (J-odd)` decomposition | `CLOSED` (`PROVED` + `EXACT_CERTIFICATE`) |
| GEOM-12–14 | Anti-diagonal BGN coframe (`192/192`), curved 3-cube Bianchi (`160/160`) & rational non-YM witness, uniform Schur+Sturm inertia (`|kappa|<=1/50`) | `EXACT_CERTIFICATE` + `PROVED` (pure $\mathbb{Q}/\mathbb{Z}$; BGN full operator `OPEN`) |
| GEOM-BB-07 | Pappo e Desargues su fasce equatoriali nella vesica, con etichettatura trifase | `PROVED` (identità proiettive esatte); `CONDITIONAL` (embedding); `OPEN` (canonicità BBGN) |
| GEOM-BB-08 | Q6 Dirichlet/Green–Kubo, spatial/temporal frequency separation, inertia, and B6/B7/B8 bipyramids with stellar/Pachner transformations | Exact finite audit added; continuum/Mosco and physical calibration OPEN |
| GEOM-NARESSI-01 | Majorana–Singer–Fano, seven quaternionic octonion subalgebras, positive G2 3-form, and signed monomial lifts | EXACT_CERTIFICATE for finite identities; Majorana-star identification and Q6 bridge OPEN |

A dossier receives a stable ID. IDs are not reused when a dossier is split, revised, or superseded.

## Evidence labels

Use these labels consistently:

- **PROVED** — established by a mathematical proof.
- **EXACT_CERTIFICATE** — established by an exact, reproducible symbolic or finite certificate.
- **NUMERIC** — supported by numerical computation, not an exact proof.
- **CONDITIONAL** — valid under explicitly stated assumptions.
- **OPEN** — unresolved or not yet established.

A successful software test is not, by itself, a mathematical proof. Record the tested claim, method, input data, software environment, and complete result.

## Repository organization

```text
.
├── README.md
├── audits/
│   ├── D01-D20_SOURCE_AND_CERTIFICATE_AUDIT.md\n│   ├── CRR6_RADIAL_TRANSVERSE_AND_SCHUR_INERTIA.md\n│   └── CRR6_ANALYTIC_DECOMPOSITION_AND_INERTIA_THEOREMS.md
├── certificates/
│   └── README.md
└── dossiers/
    ├── README.md
    ├── original-series/
    │   └── D01–D20 historical files
    └── author-sources/
        ├── Baldi source notes
        ├── Borgi source notes
        └── Guadagnuolo and B7 source notes
```

The `audits/` directory records the claim-by-claim verification state. The `certificates/` directory is the destination for reproducible scripts, exact input data, outputs, and provenance; a dossier's historical certificate label is not considered revalidated until those artifacts are present and checked.

## Dossier format

Each dossier should contain, where applicable:

1. **Identification** — title, authors, publication/preprint details, stable links.
2. **Source map** — relevant sections, pages, definitions, and theorem numbers.
3. **Mathematical content** — notation, hypotheses, constructions, and claims.
4. **Derivations** — proofs or explicit derivation steps, with dependencies.
5. **Computational audit** — code, exact inputs, outputs, and reproduction instructions.
6. **Evidence status** — one label for each substantive claim.
7. **Open questions** — unresolved points, counterexamples, and required next steps.
8. **Change log** — dated corrections and additions.

## Working principles

- Preserve the distinction between source authors' results and subsequent BBGN developments.
- Never attribute a conjecture, computational observation, or proposed bridge to an original author as a theorem.
- Keep exact and numerical evidence separate.
- Record source locations precisely; do not rely on uncited summaries.
- Do not merge pull requests unless explicitly requested by the repository owner.

## Current status

The historical D01–D20 series and supplementary author/source notes have been imported. The import preserves historical content; it is **not** a blanket re-verification of every claim.

The source-and-certificate audit is tracked in [`audits/D01-D20_SOURCE_AND_CERTIFICATE_AUDIT.md`](audits/D01-D20_SOURCE_AND_CERTIFICATE_AUDIT.md), with a mathematical claim review for D05–D20 in [`audits/D05-D20_MATHEMATICAL_CLAIM_REVIEW.md`](audits/D05-D20_MATHEMATICAL_CLAIM_REVIEW.md). Its initial inventory found that the historical dossiers refer to scripts and certificate outputs from the previous repository that have not yet been re-imported into this repository. Therefore, claims marked `EXACT_CERTIFICATE` in historical notes remain pending artifact recovery and verification here.

Current audit state:
- D01–D20 inventoried.
- Source comparison: in progress, dossier by dossier.
- Certificate recovery and reproduction: in progress.
- Borgi and Guadagnuolo author-specific dossiers: next phase after the D01–D20 source audit.
- CRR-6: the direct-sum coordinates and conditional four-sector Walsh theorem are formalized; the actual 1720-dimensional action and inertia bridge remain OPEN.
- The focused workflow tests the exact finite Walsh block algebra; it does not certify the 1720-dimensional matrix.

The focused reproducibility workflow includes the CRR-6 finite coordinate and Walsh-block tests. They certify finite Q6 algebra only, not the 1720-dimensional inertia. No pull request is merged unless explicitly requested.


## Esagrammi, Fano, Singer e Heawood

Il dossier [GEOM-BB-07](dossiers/GEOM-BB-07_PAPPUS_DESARGUES_VESICA_TRIPHASE.md) ora esplicita il programma combinatorio che precede la realizzazione proiettiva: le sei posizioni dell'esagramma determinano i sei vertici/celle da realizzare; il piano di Fano è descritto mediante la differenza ciclica {0,1,3}; Singer fornisce l'azione ciclica di ordine 7; Heawood è il grafo bipartito d'incidenza (14 vertici, 21 archi, grado 3, girth 6). La realizzazione rettangolo → tre quadrati → sei triangoli deve preservare questa struttura.

La mappa canonica esagrammi → sei vertici, la selezione a sei elementi dalla struttura Fano a sette punti, l'equivarianza rispetto a Singer e la derivazione della conica/sei tangenti per Pascal–Brianchon restano esplicitamente **OPEN**. Il certificato `certificates/geom_bb_07_pappus_desargues.py` contiene ora anche i controlli combinatori esatti per Fano, Singer e Heawood.


## Q6 / Kim — full Fano equivariance obstruction

The seven-point Fano core and the doubled Hamming diagonal remain GL(3,2)-equivariant, but a stronger result now rules out a fully equivariant dimension-six extension containing that entire core under the natural simultaneous action on both channels.

- [No-go theorem and proof](dossiers/bridges/Q6_KIM_GL3_EQUIVARIANT_NO_GO.md)
- [Exact GF(2) audit](scripts/audits/q6_kim_gl3_equivariant_no_go.py)
- [Machine-readable certificate](certificates/Q6_KIM_GL3_EQUIVARIANT_NO_GO.json)

**Status:** PROVED group-theoretic implication + EXACT_CERTIFICATE for the rank-nine coinvariant calculation. This is not a failure of Fano symmetry: it proves that the optimal [14,6,5] extension must break some of the natural GL(3,2) symmetry if it retains the full doubled [7,4,3] core. The explicit lift has orbit size 84 (stabilizer order 2); its direct-sum orbit construction is a GL(3,2)-invariant [1176,504,5] code. See the no-go dossier for the construction and exact audit.


## Q6 / Fano / Kim — complete updated synthesis

The complete geometric and coding-theoretic synthesis, including the three-axis/two-channel origin of Q6, the canonical Fano evaluation map, Kim's finite cases, the GL(3,2) no-go theorem, the 84-orbit equivariant lift, neural-network implications, evidence labels, and reproducibility map is documented in [Q6_FANO_KIM_COMPLETE_UPDATED_NOTE.md](dossiers/bridges/Q6_FANO_KIM_COMPLETE_UPDATED_NOTE.md). The single-extension equivariance status is superseded by the no-go/orbit result: [Q6_KIM_GL3_EQUIVARIANT_NO_GO.md](dossiers/bridges/Q6_KIM_GL3_EQUIVARIANT_NO_GO.md).


## Compact equivariant Q6/Fano extension

The new dossier [Q6_KIM_COMPACT_EQUIVARIANT_EXTENSION.md](dossiers/bridges/Q6_KIM_COMPACT_EQUIVARIANT_EXTENSION.md) constructs a same-length fully (GL(3,2))-invariant binary ([14,5,6]_2) code containing the complete doubled Hamming ([7,4,3]_2) core. It supersedes the 84-fold orbit direct sum as the compact symmetry-preserving extension. Exact audit, tests, and certificate: `scripts/audits/q6_kim_compact_equivariant_extension.py`, `tests/test_q6_kim_compact_equivariant_extension.py`, and `certificates/Q6_KIM_COMPACT_EQUIVARIANT_EXTENSION.json`.

## GEOM-BB-08 — Dirichlet, spectral bands and polygonal bipyramids

The new dossier `dossiers/GEOM-BB-08_DIRICHLET_SPECTRAL_BANDS_POLYGONAL_BIPYRAMIDS.md` consolidates the earlier Q6 Dirichlet/Green–Kubo work with the hexagonal, heptagonal and octagonal bipyramids. Its exact finite audit is `certificates/geom_bb_08_bipyramid_exact_audit.py`; the annotated literature review is `references/GEOM-BB-08_BIBLIOGRAPHY.md`. The dossier separates spatial graph frequencies, temporal response frequency and generalized inertial frequencies. The B6→B7→B8 edge-stellar subdivision is combinatorial and topology-preserving, not a metric isometry. Mosco convergence and physical calibration remain OPEN.


## GEOM-BB-09 — Three-axis secant geometry and vesicae

See `dossiers/GEOM-BB-09_THREE_AXIS_SECANT_VESICA_DISCRETE_CONTINUUM.md`. The dossier parametrises every secant plane by `n·x=t`, with the normal generated in the X–Y–Z frame; it defines polygonal section samples and spherical vesicae, and proves the normalized all-secants identity
[
\mathcal Q_{sec}(f)=\frac{\pi}{16}\int_{S^2}|\nabla_{S^2}f|^2dA.
]
The dossier proves a sectionwise polygon-to-circle energy estimate for H² data, with explicit O(m⁻²) error. It now also defines a global three-axis mesh: start from the coordinate octahedron ±eX, ±eY, ±eZ and recursively refine/project its faces; every mesh edge is a great-circle secant arc. Exact counts are V_l=4·4^l+2, E_l=12·4^l, F_l=8·4^l. `certificates/geom_bb_09_octahedral_secant_mesh_audit.py` checks these counts and computes NUMERIC surface-FEM diagnostics through level 3. The secant-cycle quadrature script tests m=6,7,8,16,32,64 for x,y,z,xy. Uniform geometric estimates, lifted-form Mosco convergence, vesica boundary operators and inertial convergence remain OPEN.
