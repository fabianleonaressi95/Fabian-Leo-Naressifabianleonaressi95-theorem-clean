#!/usr/bin/env python3
"""Exact compatibility audit: BBGN split 3-form versus Fano binary Spin lifts.

The Cartan/BBGN 3-form H = e123 - e456 is odd in the Clifford grading:
it exchanges S+ and S-. This audit computes its exact line stabilizer
inside the 336-element binary Fano lift and checks the induced twisted
intertwiner on the two chiral blocks.
"""
from certificates.geom_naressi_binary_spinor_intertwiner import (
    build_spinor_intertwiners, build_gammas, matmul, madd, msub, mscale,
    meq, dagger, eye, rank_field, gen_matrices, m3mul,
    IUNIT, ONE, MINUS_ONE, Z, fromq,
)


def audit_cartan_spinor_bridge(r=None):
    if r is None:
        r = build_spinor_intertwiners()

    gammas = build_gammas()
    I8 = eye(8)

    # Chirality Omega = i^3 gamma_1 ... gamma_6 = -i gamma_1...gamma_6.
    omega = mscale(gammas[0], IUNIT)
    for G in gammas[1:]:
        omega = matmul(omega, G)
    omega = mscale(omega, fromq(-1))
    plus, minus = r["plus_indices"], r["minus_indices"]

    # Clifford representative of H_tau = e_123 - e_456.
    left_volume = matmul(matmul(gammas[0], gammas[1]), gammas[2])
    right_volume = matmul(matmul(gammas[3], gammas[4]), gammas[5])
    H = msub(left_volume, right_volume)

    assert meq(matmul(H, H), mscale(I8, fromq(-2)))
    assert meq(madd(matmul(H, omega), matmul(omega, H)),
               [[Z for _ in range(8)] for _ in range(8)])

    H_pm = [[H[i][j] for j in minus] for i in plus]
    H_mp = [[H[i][j] for j in plus] for i in minus]
    assert rank_field(H_pm) == 4
    assert rank_field(H_mp) == 4

    # Enumerate one lift for each quotient element; conjugation is independent
    # of the central sign, so 168 representatives suffice for the stabilizer.
    I3 = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
    representatives = {I3: I8}
    queue = [I3]
    pos = 0
    generators = r["lifts"]
    while pos < len(queue):
        g0 = queue[pos]
        pos += 1
        U0 = representatives[g0]
        for gg, _Og, Ug in generators:
            gn = m3mul(g0, gg)
            Un = matmul(U0, Ug)
            if gn not in representatives:
                representatives[gn] = Un
                queue.append(gn)
            else:
                old = representatives[gn]
                assert meq(Un, old) or meq(Un, mscale(old, MINUS_ONE))
    assert len(representatives) == 168

    preserve = []
    reverse = []
    other = 0
    for g, U in representatives.items():
        transformed = matmul(matmul(U, H), dagger(U))
        if meq(transformed, H):
            preserve.append((g, U, 1))
        elif meq(transformed, mscale(H, MINUS_ONE)):
            reverse.append((g, U, -1))
        else:
            other += 1

    # For every element stabilizing the unoriented H-line, its off-diagonal
    # Clifford block intertwines the two chiral actions, with the line sign.
    for _g, U, sign in preserve + reverse:
        Up = [[U[i][j] for j in plus] for i in plus]
        Um = [[U[i][j] for j in minus] for i in minus]
        lhs = matmul(matmul(Um, H_mp), dagger(Up))
        rhs = H_mp if sign == 1 else mscale(H_mp, MINUS_ONE)
        assert meq(lhs, rhs)

    return {
        "quotient_order": len(representatives),
        "binary_order": 2 * len(representatives),
        "H_square": "-2 I8",
        "H_anticommutes_with_chirality": True,
        "H_plus_to_minus_rank": rank_field(H_mp),
        "H_minus_to_plus_rank": rank_field(H_pm),
        "oriented_stabilizer_order": len(preserve),
        "orientation_reversing_order": len(reverse),
        "unoriented_line_stabilizer_order": len(preserve) + len(reverse),
        "outside_line_stabilizer_order": other,
        "chiral_twisted_intertwining": True,
    }


def main():
    a = audit_cartan_spinor_bridge()
    print("GEOM-NARESSI / BBGN CARTAN-SPINOR COMPATIBILITY: EXACT PASS")
    for key, value in a.items():
        print(f"{key}: {value}")
    print("The BBGN 3-form is an invertible off-diagonal map S+ <-> S-,")
    print("not an endomorphism of either chiral sl4 block.")
    print("Its unoriented line stabilizer is certified inside GL(3,2).")


if __name__ == "__main__":
    main()
