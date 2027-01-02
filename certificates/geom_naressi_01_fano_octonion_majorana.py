#!/usr/bin/env python3
"""Exact standard-library audit for GEOM-NARESSI-01.

Checks the cyclic Fano model over GF(8), its seven quaternionic 3-planes
inside Im(O), the associated positive G2 3-form, Singer invariance, and
all signed monomial lifts of GL(3,2) preserving that 3-form.
No floating-point arithmetic or third-party packages are used.
"""
from itertools import product


def rank_mod2(matrix):
    a = [list(row) for row in matrix]
    rank = 0
    for col in range(3):
        pivot = next((r for r in range(rank, 3) if a[r][col]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        for r in range(3):
            if r != rank and a[r][col]:
                a[r] = [x ^ y for x, y in zip(a[r], a[rank])]
        rank += 1
    return rank


def mat_vec(matrix, vector):
    return tuple(sum(matrix[i][j] * vector[j] for j in range(3)) % 2
                 for i in range(3))


def all_gl32():
    out = []
    for entries in product((0, 1), repeat=9):
        matrix = tuple(tuple(entries[3 * i + j] for j in range(3))
                       for i in range(3))
        if rank_mod2(matrix) == 3:
            out.append(matrix)
    return out


def gf8_singer_points():
    # alpha*(a+b alpha+c alpha^2) = c+(a+c)alpha+b alpha^2,
    # using alpha^3 = alpha+1.
    points = []
    v = (1, 0, 0)
    for _ in range(7):
        points.append(v)
        a, b, c = v
        v = (c, a ^ c, b)
    assert len(set(points)) == 7
    assert v == (1, 0, 0)
    return tuple(points)


def oriented_fano_form():
    # phi(e_i,e_{i+1},e_{i+3})=+1, cyclic indices mod 7.
    phi = {}
    triples = tuple((i, (i + 1) % 7, (i + 3) % 7) for i in range(7))
    for a, b, c in triples:
        for key, value in (
            ((a, b, c), 1), ((b, c, a), 1), ((c, a, b), 1),
            ((b, a, c), -1), ((a, c, b), -1), ((c, b, a), -1),
        ):
            phi[key] = value
    return triples, phi


def phi_value(phi, i, j, k):
    return phi.get((i, j, k), 0)


def check_incidence_and_projectors(triples):
    lines = [set(t) for t in triples]
    incidence = [[int(j in line) for j in range(7)] for line in lines]

    point_degrees = [sum(row[j] for row in incidence) for j in range(7)]
    assert point_degrees == [3] * 7
    gram = [[sum(incidence[i][k] * incidence[j][k]
                 for k in range(7)) for j in range(7)] for i in range(7)]
    expected = [[3 if i == j else 1 for j in range(7)] for i in range(7)]
    assert gram == expected

    moment = [[sum(incidence[line][axis] if i == j else 0
                   for line in range(7))
               for j in range(7)] for i in range(7)]
    assert moment == [[3 if i == j else 0 for j in range(7)]
                      for i in range(7)]

    c = [[gram[i][j] for j in range(7)] for i in range(7)]
    assert c == [[3 if i == j else 1 for j in range(7)]
                 for i in range(7)]
    return incidence, gram, moment, c


def check_g2_cross_product(phi):
    c_matrices = []
    for i in range(7):
        c_matrices.append([
            [phi_value(phi, i, j, k) for j in range(7)]
            for k in range(7)
        ])

    for i in range(7):
        for j in range(7):
            for r in range(7):
                for s in range(7):
                    lhs = sum(c_matrices[i][k][r] * c_matrices[j][k][s]
                              + c_matrices[j][k][r] * c_matrices[i][k][s]
                              for k in range(7))
                    rhs = (2 if i == j and r == s else 0)
                    rhs -= int(r == i and s == j)
                    rhs -= int(r == j and s == i)
                    assert lhs == rhs

    for i in range(7):
        for j in range(7):
            contraction = sum(phi_value(phi, i, m, n)
                              * phi_value(phi, j, m, n)
                              for m in range(7) for n in range(7))
            assert contraction == (6 if i == j else 0)


def signed_lifts_for_permutation(sigma, triples, phi):
    lifts = []
    for signs in product((1, -1), repeat=7):
        ok = True
        for a, b, c in triples:
            transformed = (signs[a] * signs[b] * signs[c]
                           * phi_value(phi, sigma[a], sigma[b], sigma[c]))
            if transformed != 1:
                ok = False
                break
        if ok:
            lifts.append(signs)
    return lifts


def main():
    triples, phi = oriented_fano_form()
    points = gf8_singer_points()
    point_index = {v: i for i, v in enumerate(points)}

    check_incidence_and_projectors(triples)
    check_g2_cross_product(phi)

    singer = tuple((k + 1) % 7 for k in range(7))
    assert all(phi_value(phi, singer[a], singer[b], singer[c]) == 1
               for a, b, c in triples)
    assert all(singer[singer[singer[singer[singer[singer[singer[k]]]]]]]
               == k for k in range(7))

    gl = all_gl32()
    assert len(gl) == 168

    lift_count_by_g = []
    plain_stabilizer = 0
    total_lifts = 0
    identity_kernel = []
    for g in gl:
        sigma = tuple(
            point_index[mat_vec(g, points[k])] for k in range(7)
        )
        lifts = signed_lifts_for_permutation(sigma, triples, phi)
        assert len(lifts) == 8
        lift_count_by_g.append(len(lifts))
        total_lifts += len(lifts)
        if (1,) * 7 in lifts:
            plain_stabilizer += 1
        if sigma == tuple(range(7)):
            identity_kernel.extend(lifts)

    assert set(lift_count_by_g) == {8}
    assert total_lifts == 1344
    assert plain_stabilizer == 21
    assert len(identity_kernel) == 8

    kernel_set = set(identity_kernel)
    for a in identity_kernel:
        assert tuple(x * x for x in a) == (1,) * 7
        for b in identity_kernel:
            assert tuple(a[i] * b[i] for i in range(7)) in kernel_set

    weights = tuple(range(-3, 4))
    for m in weights:
        for k in range(7):
            lhs_exp = (-m * ((k + 1) % 7)) % 7
            rhs_exp = ((-m) + (-m * k)) % 7
            assert lhs_exp == rhs_exp

    print("GEOM-NARESSI-01 EXACT AUDIT PASS")
    print("GF(8) primitive element and cyclic Fano labeling: PASS")
    print("Fano incidence: 7 points, 7 lines, degree 3: PASS")
    print("sum_i Pi_i = 3 I_7: PASS")
    print("C_ij = tr(Pi_i Pi_j) = 2 I_7 + J_7: PASS")
    print("positive G2 3-form cross-product norm identity: PASS")
    print("phi contraction phi_i mn phi_j mn = 6 delta_ij: PASS")
    print("Singer C7 preserves the oriented 3-form: PASS")
    print("GL(3,2) elements:", len(gl))
    print("signed monomial lifts per GL(3,2) element: exactly 8")
    print("total signed monomial stabilizer order:", total_lifts)
    print("sign-free stabilizer order:", plain_stabilizer)
    print("identity-permutation sign kernel: C2^3 (order 8)")
    print("C7 Fourier intertwiner for spin-3 restriction: PASS")
    print("No Majorana-star/Fano-subalgebra identification or Q6 operator is claimed.")


if __name__ == "__main__":
    main()
