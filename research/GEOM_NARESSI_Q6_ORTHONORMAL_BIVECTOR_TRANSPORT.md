# GEOM-NARESSI — Q6 orthonormal transport of the Fano–Majorana bivector intertwiner

## 1. Input conventions

This dossier composes two fixed constructions:

- GEOM-BB-13C: the Fano augmentation basis \(b_j=e_j-e_7\), Gram matrix \(G=I_6+J_6\), and orthonormalizing map
  \[
  S=I_6+\frac{\sqrt7-1}{6}J_6,\qquad S^TS=G.
  \]
- PR #119: \(W=V_6\oplus V_8\), its canonical projectors \(P_6,P_8\), bases \(U_6,U_8\), and the exact rational \(15\times8\) intertwiner \(M:V_8\to\Lambda^2V_6\).

The map \(T:W\to\mathbb Q^6\) in the certificate is the point-incidence contraction (first six point coordinates). Restricted to \(V_6\), it identifies the \(V_6\) coordinates with the augmentation basis \(b_1,\ldots,b_6\).

## 2. Transport formula

The change of frame from the chosen \(U_6\)-basis to the orthonormal Q6 Majorana axes is
\[
B_6=S\,T\,U_6.
\]
It is algebraic over \(\mathbb Q(\sqrt7)\). The transported bivector intertwiner is
\[
\boxed{M_{Q6}=\Lambda^2(B_6)M.}
\]
It is a \(15\times8\) matrix over \(\mathbb Q(\sqrt7)\), with columns indexed by the rational Fano \(V_8\) basis \(U_8\), and rows in the orthonormal Q6 bivector basis \((\gamma_i\wedge\gamma_j)_{i<j}\).

For \(g\in GL(3,2)\), let \(\rho_6(g)\) be the 6D augmentation matrix of GEOM-BB-13C and
\[
O(g)=S\rho_6(g)S^{-1}\in SO(6).
\]
If \(R_6(g),R_8(g)\) are the actions in the \(U_6,U_8\) bases, the exact identities are
\[
O(g)B_6=B_6R_6(g),
\qquad
\Lambda^2(O(g))M_{Q6}=M_{Q6}R_8(g).
\]
The certificate checks these on the six elementary transvections generating \(GL(3,2)\), with exact arithmetic in \(\mathbb Q(\sqrt7)\).

## 3. Metric normalization

Let \(H_W\) be the direct sum of seven \(A_2\) Gram blocks
\[
\begin{pmatrix}2&1\\1&2\end{pmatrix},
\]
and \(H_8=U_8^TH_WU_8\) the induced metric on the Fano \(V_8\) basis. The audit verifies the stronger exact identity
\[
\boxed{M_{Q6}^TM_{Q6}=\frac1{192}H_8.}
\]
Consequently
\[
\boxed{8\sqrt3\,M_{Q6}}
\]
is an isometry from \(V_8\), with its induced incidence metric, onto the 8D invariant subspace of the 15D Majorana bivector space.

The normalization is not fitted numerically: it is the exact rational scalar \(1/192\) in \(\mathbb Q(\sqrt7)\).

## 4. Spin obstruction is preserved, not bypassed

GEOM-BB-13D proves that the specific homomorphism \(GL(3,2)\to SO(6)\) does **not** lift homomorphically to \(Spin(6)\): every nontrivial involution acts as a \(\pi\)-rotation in one plane, whose Spin preimages square to the central \(-1\). This result is unchanged by conjugating the vector representation with \(S\).

The new \(M_{Q6}\) lives in the bivector/adjoint representation. The central element of the Spin double cover acts trivially on bivectors, so the intertwiner is compatible with the binary cover \(2.GL(3,2)\cong SL(2,7)\), but it does not choose a splitting and does not by itself give an 8D spinor representation.

**Important distinction:** the Fano module \(V_8\) is an 8D irreducible representation of the quotient \(GL(3,2)\); the three-mode Majorana Fock space is also 8D but, under the binary Spin group, decomposes into two chiral 4D modules. Equal dimensions do not identify these representations. No such identification is claimed.

## 5. Status

- **PROVED / EXACT_CERTIFICATE:** \(B_6=STU_6\) is the explicit Q6 orthonormal-frame transport.
- **EXACT_CERTIFICATE:** \(M_{Q6}=\Lambda^2(B_6)M\) intertwines the Fano \(V_8\) action with the Q6 Majorana bivector action.
- **EXACT_CERTIFICATE:** \(M_{Q6}^TM_{Q6}=\frac1{192}H_8\); hence \(8\sqrt3\,M_{Q6}\) is an isometry.
- **PROVED:** the non-split Spin obstruction of GEOM-BB-13D remains; this construction does not circumvent it.
- **OPEN:** explicit matrices for the embedded binary group \(SL(2,7)\subset Spin(6)\) on the two chiral 4D Fock sectors, and comparison with the BBGN quaternionic/Cartan phase convention.
- **OPEN:** a Q6 cellular CSS chain map. This representation-level intertwiner is not yet a chain map.

Run:
\`python certificates/geom_naressi_fano_q6_orthonormal_transport.py\`
and:
\`python -m unittest discover -s tests -p "test_geom_naressi_fano_q6_orthonormal_transport.py" -v\`.
