"""Check certificates.tsv on its own: it never looks at an elliptic curve and shares no code with the
script that wrote the file.

For every line "n a b c d" it checks, with Python integers,

    n > 0,  a > 0,  b > 0,  d > 0,  a*a + b*b == c*c,  a*b == 2*n*d*d,

that is, a right triangle with sides a/d, b/d, c/d and area n. It also checks that n strictly increases.
With --rank LMFDB_DIR/CN.rank it further checks that the certified n are exactly those of positive rank
(a consistency check against the source; the certificates do not depend on it).

Usage: python scripts/check_certificates.py certificates.tsv [--rank CN.rank] [--count N]
"""
import sys

if hasattr(sys, "set_int_max_str_digits"):   # hypotenuses reach tens of thousands of digits
    sys.set_int_max_str_digits(0)


def main():
    args = sys.argv[1:]
    if not args:
        sys.exit(__doc__)
    path = args[0]
    rank_path = args[args.index("--rank") + 1] if "--rank" in args else None
    want = int(args[args.index("--count") + 1]) if "--count" in args else None
    seen, last = [], 0
    with open(path, encoding="ascii") as f:
        for k, line in enumerate(f, 1):
            parts = line.split("\t")
            if len(parts) != 5:
                sys.exit(f"line {k}: expected 5 tab-separated integers")
            n, a, b, c, d = (int(p) for p in parts)
            if n <= last:
                sys.exit(f"line {k}: n = {n} does not increase")
            if not (n > 0 and a > 0 and b > 0 and d > 0):
                sys.exit(f"line {k}: n = {n}: n, a, b and d must be positive")
            if a * a + b * b != c * c:
                sys.exit(f"line {k}: n = {n}: a^2 + b^2 != c^2")
            if a * b != 2 * n * d * d:
                sys.exit(f"line {k}: n = {n}: a*b != 2*n*d^2")
            last = n
            seen.append(n)
    if want is not None and len(seen) != want:
        sys.exit(f"{len(seen)} certificates, expected {want}")
    if rank_path:
        positive = []
        with open(rank_path, encoding="ascii") as f:
            for line in f:
                n, r = line.split()
                if int(r) > 0:
                    positive.append(int(n))
        if positive != seen:
            missing = sorted(set(positive) - set(seen))[:10]
            extra = sorted(set(seen) - set(positive))[:10]
            sys.exit(f"certified n differ from positive rank: missing {missing}, extra {extra}")
    print(f"{len(seen)} certificates check" + (" and match the positive-rank n" if rank_path else ""))


if __name__ == "__main__":
    main()
