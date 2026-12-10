#!/usr/bin/env python3
"""Finite clock-alias witness over Q(sqrt(3)); standard library only.

No simulation, floating-point comparison, symbolic package, or inference call.
Run: python3 experiments/21-s6-emergent-structure-20261210/check_exact.py
The general theorems are in CLOCK_PROOF_R1.md; this checks a finite witness.
"""
from fractions import Fraction as R
from datetime import datetime, timezone
import hashlib
import json


class K:
    __slots__ = ('a', 'b')

    def __init__(self, a=0, b=0):
        self.a, self.b = R(a), R(b)

    def __add__(self, other):
        if not isinstance(other, K):
            other = K(other)
        return K(self.a + other.a, self.b + other.b)

    __radd__ = __add__

    def __neg__(self):
        return K(-self.a, -self.b)

    def __sub__(self, other):
        return self + (-other if isinstance(other, K) else -K(other))

    def __rsub__(self, other):
        return K(other) + -self

    def __mul__(self, other):
        if not isinstance(other, K):
            other = K(other)
        return K(self.a * other.a + 3 * self.b * other.b,
                 self.a * other.b + self.b * other.a)

    __rmul__ = __mul__

    def __eq__(self, other):
        if not isinstance(other, K):
            other = K(other)
        return self.a == other.a and self.b == other.b

    def sign(self):
        a, b = self.a, self.b
        if b == 0:
            return (a > 0) - (a < 0)
        if a == 0:
            return (b > 0) - (b < 0)
        if a > 0 and b > 0:
            return 1
        if a < 0 and b < 0:
            return -1
        # sqrt(3) is irrational, so equality is impossible here.
        assert a*a != 3*b*b
        return ((a*a > 3*b*b) - (a*a < 3*b*b)) * ((a > 0) - (a < 0))

    def record(self):
        return [str(self.a), str(self.b)]


N = 12


def add(a, b):
    return [[a[i][j]+b[i][j] for j in range(N)] for i in range(N)]


def scale(x, a):
    return [[x*a[i][j] for j in range(N)] for i in range(N)]


def mul(a, b):
    return [[sum((a[i][k]*b[k][j] for k in range(N)), K())
             for j in range(N)] for i in range(N)]


def comm(a, b):
    return add(mul(a, b), scale(-1, mul(b, a)))


def zero(a):
    return all(x == 0 for row in a for x in row)


def equal(a, b):
    return zero(add(a, scale(-1, b)))


def digest(a):
    return hashlib.sha256(json.dumps([[x.record() for x in row] for row in a],
                                    separators=(',', ':')).encode()).hexdigest()


def trace(a):
    return sum((a[i][i] for i in range(N)), K())


def generator_check(a):
    assert all(sum(row, K()) == 0 for row in a)
    assert all(sum((a[i][j] for i in range(N)), K()) == 0 for j in range(N))
    entries = [a[i][j] for i in range(N) for j in range(N) if i != j]
    assert all(x.sign() == 1 for x in entries)
    smallest = entries[0]
    for x in entries[1:]:
        if (x-smallest).sign() < 0:
            smallest = x
    return smallest.record()


I = [[K(i == j) for j in range(N)] for i in range(N)]
J = [[K(R(1, N)) for j in range(N)] for i in range(N)]
C = [[K(j == (i+1) % N) for j in range(N)] for i in range(N)]
cosines = [K(1), K(0, R(1, 2)), K(R(1, 2)), K(), K(-R(1, 2)),
           K(0, -R(1, 2)), K(-1), K(0, -R(1, 2)), K(-R(1, 2)),
           K(), K(R(1, 2)), K(0, R(1, 2))]
A = [[R(1, 6)*cosines[(i+j) % N] for j in range(N)] for i in range(N)]
P = [[R(1, 6)*cosines[(i-j) % N] for j in range(N)] for i in range(N)]
assert equal(mul(A, A), P)
assert equal(mul(P, A), A)
assert equal(mul(P, P), P)
assert all(sum(row, K()) == 0 for row in A)

t = R(1, 1000)
S = add(I, scale(t, A))
Sinv = add(add(I, scale(-t/(1-t*t), A)), scale(t*t/(1-t*t), P))
assert equal(mul(S, Sinv), I)
Q0 = add(add(scale(K(0, 4), C), scale(K(7, -4), J)), scale(-7, I))
Q1 = mul(mul(S, Q0), Sinv)
minimum0, minimum1 = generator_check(Q0), generator_check(Q1)
assert not equal(Q0, Q1)
assert trace(Q0) == trace(Q1)
assert trace(Q0)*R(-1, N) == K(R(77, 12), R(1, 3))
assert not zero(comm(Q0, A))

M0, M1 = add(I, scale(-1, Q0)), add(I, scale(-1, Q1))
cube0, cube1 = mul(mul(M0, M0), M0), mul(mul(M1, M1), M1)
assert equal(cube0, cube1)
assert zero(comm(cube0, A))
assert equal(mul(cube0, P), scale(-64, P))

# Equal MEAN, not equal scale: Erlang-three scale=1 and Erlang-two scale=3/2.
L0, L1 = add(I, scale(-R(3, 2), Q0)), add(I, scale(-R(3, 2), Q1))
assert not equal(mul(L0, L0), mul(L1, L1))

# Rational scalar checks for the p=1/4 mixture collision, avoiding sqrt(23).
p, q, x, y2 = R(1, 4), R(3, 4), R(5, 4), R(575, 16)
assert x > 1 and x < q/(2*p)
assert x*x*(2*p*x+3*q)+(2*p*x-q)*y2 == 0
assert -p/(y2-3*x*x) == -R(1, 125)
assert (3-R(1, 3)**2)/(3-R(1, 3))**2 == R(13, 32)

print(json.dumps({
    'utc': datetime.now(timezone.utc).isoformat(),
    'arithmetic': 'Exact Q(sqrt(3)), rational pairs and squared sign comparisons',
    'dimension': N, 'similarity_parameter': str(t),
    'strict_off_diagonal_entries_per_generator': N*(N-1),
    'minimum_Q0_entry_a_plus_b_sqrt3': minimum0,
    'minimum_Q1_entry_a_plus_b_sqrt3': minimum1,
    'activity_a_plus_b_sqrt3': (trace(Q0)*R(-1, N)).record(),
    'Q0_sha256': digest(Q0), 'Q1_sha256': digest(Q1),
    'equal_Erlang3_inverse_kernels_cube_sha256': digest(cube0),
    'equal_mean_Erlang2_distinguishes': True,
    'p_quarter_collision_value': '-1/125',
    'mixture_boundary_CV_squared': '13/32',
    'status': 'PASS; finite witness only, not general theorem verification'
}, indent=2))
