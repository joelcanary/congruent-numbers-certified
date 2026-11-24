"""Turn the LMFDB generators into integer certificates: one line "n a b c d" per congruent n <= 10^6.

A positive integer n is congruent when it is the area of a right triangle with rational sides. If (x, y)
is a point of E_n : y^2 = x^3 - n^2 x with y != 0, then

    legs |(x^2 - n^2) / y| and |2 n x / y|,  hypotenuse |(x^2 + n^2) / y|

is such a triangle (the classical correspondence; see Koblitz, Introduction to Elliptic Curves and Modular
Forms, chapter I). The formula is only how certificates are found: it is not trusted, see below. Over a common denominator d the sides are a/d, b/d, c/d with integers

    a, b, d > 0,   a^2 + b^2 = c^2,   a b = 2 n d^2,

and that is all a certificate has to satisfy; nothing about the curve is needed to check it. For every n
whose rank in CN.rank is positive, the FIRST generator listed in CN.MWgroup is used. Every step uses
exact rationals; a point off the curve, y = 0, or a missing generator stops the run with its n.

Output (in OUT):
  certificates.tsv   n<TAB>a<TAB>b<TAB>c<TAB>d, increasing n
  summary.json       counts by rank, number of certificates, largest number of digits

Usage: python scripts/make_certificates.py LMFDB_DIR OUT
"""
import json
import os
import re
import sys
from fractions import Fraction
from math import gcd

if hasattr(sys, "set_int_max_str_digits"):   # hypotenuses reach tens of thousands of digits
    sys.set_int_max_str_digits(0)

NUMBER = re.compile(r"-?\d+(?:/\d+)?")


def certificate(n, x, y):
    if y == 0 or y * y != x ** 3 - n * n * x:
        raise ValueError(f"n = {n}: ({x}, {y}) is not a point of E_n with y != 0")
    a, b, c = abs((x * x - n * n) / y), abs(2 * n * x / y), abs((x * x + n * n) / y)
    d = a.denominator * b.denominator // gcd(a.denominator, b.denominator)
    d = d * c.denominator // gcd(d, c.denominator)
    A, B, C = int(a * d), int(b * d), int(c * d)
    g = gcd(gcd(A, B), gcd(C, d))
    A, B, C, d = A // g, B // g, C // g, d // g
    if not (A > 0 and B > 0 and d > 0 and A * A + B * B == C * C and A * B == 2 * n * d * d):
        raise ValueError(f"n = {n}: the triangle from ({x}, {y}) does not check")
    return A, B, C, d


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    src, out = sys.argv[1:]
    os.makedirs(out, exist_ok=True)
    rank = {}
    with open(os.path.join(src, "CN.rank"), encoding="ascii") as f:
        for line in f:
            n, r = line.split()
            rank[int(n)] = int(r)
    by_rank, count, digits = {}, 0, 0
    with open(os.path.join(src, "CN.MWgroup"), encoding="ascii") as f, \
            open(os.path.join(out, "certificates.tsv"), "w", encoding="ascii", newline="\n") as w:
        last = 0
        for line in f:
            if not line.strip():
                continue
            head, rest = line.split("\t", 1)
            n = int(head)
            if n <= last:
                raise ValueError(f"n = {n} after n = {last}: CN.MWgroup is not in increasing order")
            last = n
            r = rank[n]
            by_rank[r] = by_rank.get(r, 0) + 1
            if r <= 0:
                continue
            m = re.match(r"\s*\[\s*\[([^\]]*)\]", rest)
            if not m or "?" in m.group(1):
                raise ValueError(f"n = {n}: rank {r} but no first generator")
            x, y = (Fraction(t) for t in NUMBER.findall(m.group(1))[:2])
            A, B, C, d = certificate(n, x, y)
            w.write(f"{n}\t{A}\t{B}\t{C}\t{d}\n")
            count += 1
            digits = max(digits, len(str(C)))
    if set(rank) != set(range(1, len(rank) + 1)):
        raise ValueError("CN.rank does not list every n from 1 on")
    summary = {"curves": len(rank), "by_rank": {str(k): by_rank[k] for k in sorted(by_rank)},
               "positive_rank": sum(v for k, v in by_rank.items() if k > 0),
               "certificates": count, "max_digits_hypotenuse_numerator": digits}
    with open(os.path.join(out, "summary.json"), "w", encoding="ascii", newline="\n") as f:
        json.dump(summary, f, indent=1)
        f.write("\n")
    print(json.dumps(summary))


if __name__ == "__main__":
    main()
