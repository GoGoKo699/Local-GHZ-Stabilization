"""Certify the real-part gap on the seven-state GHZ path by exact arithmetic.

Run with Python 3.10+ and SymPy. The reverse-wall drift estimate in the
accompanying proof excludes any slower modes outside this invariant sector.
"""

from math import gcd

import sympy as sp


def path_polynomial():
    """Characteristic polynomial of the n=6, a=1/5 path Lindbladian."""
    a = sp.Rational(1, 5)
    identity = sp.eye(7)
    b = sp.zeros(6, 7)
    for j in range(6):
        b[j, j] = a if j == 0 else 1
        b[j, j + 1] = -a if j == 5 else -1
    h = b.T * b
    left = identity[:, 0] * b[0, :]
    right = -identity[:, -1] * b[-1, :]
    # Row-major vectorization maps X rho Y^dagger to X tensor conjugate(Y).
    generator = -sp.I * h - (left.T * left + right.T * right) / 2
    kron = sp.kronecker_product
    lindblad = (kron(generator, identity) + kron(identity, generator.conjugate())
                + kron(left, left) + kron(right, right))
    s = sp.Symbol("s")
    p = sp.Poly(lindblad.charpoly(s).as_expr(), s, domain=sp.QQ)
    if p.degree() != 49 or p.nth(0) != 0 or p.nth(1) == 0:
        raise ArithmeticError("Expected a degree-49 polynomial with a simple zero")
    return p


def right_count(p, threshold):
    """Count roots to the right of -threshold by Routh's sign rule."""
    # The roots of p(s - threshold) are those of p shifted to the right.
    integer_poly = p.shift(-threshold).clear_denoms(convert=True)[1]
    coef = list(map(int, integer_poly.all_coeffs()))
    previous, current = coef[::2], coef[1::2]
    if len(previous) != len(current):
        raise ValueError("This implementation expects odd degree")
    first_column = [previous[0], current[0]]
    if 0 in first_column:
        raise ArithmeticError("Zero pivot in the initial Routh rows")
    for _ in range(p.degree() - 1):
        # Multiply the usual next row by abs(current[0]) and then remove
        # its integer content. Both operations preserve the row's sign.
        sign = 1 if current[0] > 0 else -1
        row = [sign * (current[0] * x - previous[0] * y)
               for x, y in zip(previous[1:], current[1:])] + [0]
        if not row[0]:
            raise ArithmeticError("Degenerate Routh array")
        content = gcd(*row)
        previous, current = current, [x // content for x in row]
        first_column.append(current[0])
    return sum((x > 0) != (y > 0)
               for x, y in zip(first_column, first_column[1:]))


def main():
    p = path_polynomial()
    bounds = ("0.00179070176669", "0.00179070176670")
    for bound, expected in zip(bounds, (1, 2)):
        count = right_count(p, sp.Rational(bound))
        print(f"Roots with Re(s) > -{bound} including zero: {count}")
        if count != expected:
            raise ArithmeticError("Unexpected right-half-plane count")
    print(f"{bounds[0]} < path real-part gap < {bounds[1]}")


if __name__ == "__main__":
    main()
