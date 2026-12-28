"""Finite diagnostic checks for exact coherent outputs. Run with Python and NumPy."""
from fractions import Fraction
from math import ceil, comb, sqrt

import numpy as np


def binomial(n):
    return np.array([comb(n, i) / 2**n for i in range(n + 1)])


def check_renewal(n, p):
    """Compare the recurrence to a random stopped stock of full batches."""
    weights = [Fraction(comb(n, i), 2**n) for i in range(n + 1)]
    exact = []
    for j in range(256):
        demand = sum(weights[i] * exact[j-i] for i in range(1, min(n, j)+1))
        exact.append(((1-p)*(j == 0) + p*demand) / (1-p*weights[0]))
        col = p*sum(weights[i]*exact[j-i] for i in range(min(j, n)+1))
        assert exact[j] - col == (1-p)*(j == 0)
    stock = np.zeros(len(exact))
    for k in range(192):
        probs = binomial(k*n)[:len(stock)]
        stock[:len(probs)] += (1-float(p))*float(p)**k * probs
    np.testing.assert_allclose(stock, list(map(float, exact)), atol=2e-14, rtol=0)
    mean = p*n/(2*(1-p))
    assert abs(sum(j*w for j, w in enumerate(exact)) - mean) < Fraction(1, 10**10)
    print(f"N={n}, p={p}, mean={mean}, omitted probability={float(1-sum(exact)):.3g}")


def profiles(n, failure, radius):
    x = np.arange(-radius-n//2, radius+n//2+1)
    if failure == 0:
        final = np.maximum(1-(x/radius)**2, 0)**4
    else:
        length = sqrt(n/failure)
        final = np.exp(-abs(x)/(2*length))*np.maximum(1-abs(x)/radius, 0)**4
    final /= final.sum()
    demand = (1-failure)*np.convolve(final, binomial(n), mode="same")
    initial = demand.copy()
    if failure:
        extra = np.maximum(demand-final, 0)
        center = final*(abs(x) <= length)
        initial = final + extra - extra.sum()*center/center.sum()
    assert np.all(initial >= demand-2e-15)
    assert np.min(initial) >= 0 and abs(initial.sum()-1) < 1e-13
    return initial, final


def check_filter(n, failure, radius):
    """Build columns in the computational basis, independently of convolution."""
    initial, final = profiles(n, failure, radius)
    dim = len(initial)
    prob = 1-failure
    col_norm2 = np.zeros(dim)
    achieved = np.zeros((dim, 2**n))
    for r, weight in enumerate(final):
        if weight == 0:
            continue
        for word in range(2**n):
            j = r + word.bit_count() - n//2
            assert 0 <= j < dim and initial[j] > 0
            element = sqrt(prob*weight/(2**n * initial[j]))
            col_norm2[j] += element**2
            achieved[r, word] = element*sqrt(initial[j])
    assert col_norm2.max() <= 1+2e-12
    assert abs(np.sum(achieved**2)-prob) < 1e-12
    target = np.outer(np.sqrt(final), np.full(2**n, 2**(-n/2)))
    np.testing.assert_allclose(achieved/sqrt(prob), target, atol=2e-14, rtol=0)


def main():
    for n, p in [(2, Fraction(1, 2)), (4, Fraction(3, 4)), (6, Fraction(2, 3))]:
        check_renewal(n, p)
    for n in (2, 4, 8):
        for failure in (0, .5, .125):
            check_filter(n, failure, 96)
    for n in (2, 8, 32, 128):
        for failure in (.5, .125, .01, .001):
            errors = []
            for scale in (12, 24, 48):
                initial, final = profiles(n, failure, ceil(scale*sqrt(n/failure)))
                u, v = np.sqrt(initial), np.sqrt(final)
                distance = np.linalg.norm(u-v)*sqrt((1+u@v)/2)
                errors.append(distance/failure)
            assert errors[2] < errors[1] < errors[0]
    print("Passed 3 renewal comparisons, 9 sector filters and 48 finite tapered profiles.")


if __name__ == "__main__":
    main()
