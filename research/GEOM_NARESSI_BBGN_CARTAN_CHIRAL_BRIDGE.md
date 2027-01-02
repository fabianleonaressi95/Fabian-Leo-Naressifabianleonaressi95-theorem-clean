# GEOM-NARESSI — BBGN Cartan–spinor chiral bridge

**Status:** exact algebraic identities and exact intertwining test PASS; identification of the discrete stabilizer with a quaternionic subgroup remains OPEN.

## 1. Clifford-grade obstruction

Let \(\gamma_1,\ldots,\gamma_6\) be the six Majorana generators in the exact Fock representation used by the binary-spinor certificate. Set
\[
H_\tau=\gamma_1\gamma_2\gamma_3-\gamma_4\gamma_5\gamma_6,
\qquad
\Omega=-i\gamma_1\gamma_2\gamma_3\gamma_4\gamma_5\gamma_6.
\]
Here \(\Omega\) is the chirality operator and \(S^+,S^-\) are its two four-dimensional eigenspaces.

The exact certificate verifies
\[
H_\tau^2=-2I_8,
\qquad
H_\tau\Omega+\Omega H_\tau=0.
\]
Thus \(H_\tau\) is odd in the Clifford grading and exchanges the two chiral sectors. In block form,
\[
H_\tau=
\begin{pmatrix}
0&H_{+-}\\
H_{-+}&0
\end{pmatrix},
\]
with both off-diagonal blocks of exact rank four. In particular, each block is an isomorphism between the two chiral four-spaces.

This is structurally different from the Fano bivectors, which are even Clifford elements and preserve \(S^+\) and \(S^-\) separately. Consequently, the BBGN 3-form is a natural off-diagonal bridge between the two chiral representations; it is not an endomorphism in either individual \(\mathfrak{sl}_4\).

## 2. Binary Fano action and twisted intertwining

The binary-spinor certificate constructs the non-split double cover of the 168-element quotient action, of order 336. For the conjugation action on \(H_\tau\), the central sign of a lift is immaterial, so the Cartan audit enumerates one representative for each of the 168 quotient elements.

For every element that preserves the unoriented line \([H_\tau]\), the exact audit determines whether
\[
U H_\tau U^{-1}=+H_\tau
\quad\text{or}\quad
U H_\tau U^{-1}=-H_\tau.
\]
Writing the sign as \(\varepsilon(U)\in\{+1,-1\}\), the corresponding off-diagonal block satisfies the twisted relation
\[
U_- H_{-+} U_+^\dagger
=\varepsilon(U)H_{-+}.
\]
The automated test verifies this relation for every element in the unoriented line stabilizer.

The exact test also verifies that the two chiral four-dimensional representations are irreducible over the certificate's exact coefficient field, and that the Fano module \(V_8\) embeds equivariantly and injectively into each \(\operatorname{End}_0(S^+)\) and \(\operatorname{End}_0(S^-)\). It does not identify \(V_8\) with either four-dimensional spinor module.

## 3. What is and is not established

### EXACT_CERTIFICATE
- \(H_\tau^2=-2I_8\).
- \(H_\tau\) anticommutes with chirality.
- Both chiral off-diagonal blocks have rank four.
- The twisted intertwining identity holds for all enumerated elements stabilizing \([H_\tau]\).
- The test runs in GitHub Actions together with the binary-spinor certificate.

### OPEN
- The numerical orders and abstract group structure of the orientation-preserving stabilizer, orientation-reversing part, and full unoriented line stabilizer have not yet been reported by the CI log.
- Equality of that stabilizer with a proposed quaternionic subgroup is not established.
- The identification of the off-diagonal map with the geometric quaternionic fibres in the B7/BGTD/Cartan dossiers remains open.
- No full equivalence between the B7 Cartan construction and the Q6 BBGN model follows from this certificate alone.

## 4. Reproducibility

Certificate:
- `certificates/geom_naressi_cartan_quaternionic_spinor_bridge.py`

Regression test:
- `tests/test_geom_naressi_binary_spinor_intertwiner.py`

The dedicated script prints the exact stabilizer counts when run directly:
`python certificates/geom_naressi_cartan_quaternionic_spinor_bridge.py`

The binary-spinor workflow has been extended to run this script explicitly, in addition to the regression test.

## 5. Verification record

- Binary-spinor and Cartan-bridge regression test: PASS.
- GitHub Actions run: [53334135587](https://github.com/fabianleonaressi95/BBGN-Research/actions/runs/53334135587).
- Tested head: `40fbafb640262027dc4a68356838c0445891f570`.
- Workflow instrumentation commit adding direct Cartan-audit output: `69c60b6c8e07a0769543a3c7c6bad7b01dcb982f`.

The direct-output instrumentation is not included in the verification run above; the stabilizer counts therefore remain OPEN pending a run of the updated workflow.
