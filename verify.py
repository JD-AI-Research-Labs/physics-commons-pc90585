"""Rational checks of the kernel identities and examples, Python 3.9+."""
from fractions import Fraction as Q
from math import comb


def G(x, z, eta):
    return 1 / (1 + (1 - eta) * z / (1 - z) * (1 - x))


def R(x, z, eta):
    return 1 - eta * (1 - x) * G(x, z, eta)


def W(a, z):
    return (1 - z**a) / (1 - z**(1 + a))


def loss(v, i, j):
    return comb(i, j) * v**j * (1 - v)**(i - j)


def amp(g, i, j):
    return comb(j, i) * (1 - 1/g)**(j - i) / g**(i + 1)


def transition(eta, z, i, j):
    gain = 1 + (1 - eta) * z / (1 - z)
    return sum(loss(eta / gain, i, k) * amp(gain, k, j)
               for k in range(min(i, j) + 1))


def channels():
    tests = offsets = 0
    for z in (Q(1, 5), Q(1, 2), Q(4, 5)):
        for eta in (Q(1, 4), Q(7, 10), Q(97, 100)):
            for b in (1, 3, 9):
                c = (1 - eta) * z / (1 - z)
                g = (1 + c) / eta
                v = 1 / (1 + c)
                w = z**(1 + b)
                gp = 1 / (1 - w * (1 - 1/g))
                u = w * gp / g
                r = 1 - v + v*u
                assert r == z * R(z**b, z, eta)
                for i in range(7):
                    for j in range(7):
                        fwd = transition(eta, z, i, j)
                        adj = transition(eta, z, j, i)
                        assert z**i * fwd == z**j * adj
                        lhs = w**j * adj
                        rhs = 0
                        for k in range(min(i, j) + 1):
                            old = w**j * loss(eta/(1+c), j, k) * amp(1+c, k, i)
                            new = gp/(g*eta) * r**i * loss(v*u/r, i, k) * amp(gp, k, j)
                            assert old == new
                            rhs += new
                            offsets += 1
                        assert lhs == rhs
                        tests += 1
    print("number transitions and reversibility", tests)
    print("individual loss-amplifier paths", offsets)


def examples():
    # z=9/16, q=2/3, p=1/2. W(a) uses z**(1/2)=3/4.
    z = Q(9, 16)
    root = Q(3, 4)
    eta = (1 - root) / (1 - z*root) / W(1, z)
    assert eta == Q(25, 37)
    assert R(z, z, eta) == root
    print("endpoint-branch transmissivity", eta)

    # z=1/2, q=1/5, p=1/10. Use an upper rational root.
    z, eta = Q(1, 2), Q(471, 500)
    assert eta < W(4, z) / W(9, z)
    assert eta**2 < Q(8, 9)
    x = Q(23, 20)**5
    majorant = Q(107242, 100000)
    assert G(x, z, eta) > 0
    assert 0 < R(x, z, eta) < majorant**10
    ratio = G(x, z, eta) * (2-Q(23, 20))**5 / (2-majorant)**10
    assert ratio < Q(9997, 10000)
    print("strict failure at", eta, "ratio < 9997/10000")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    channels()
    examples()
