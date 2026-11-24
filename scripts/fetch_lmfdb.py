"""Download the two LMFDB files this package is built from, and check them against data/lmfdb-sha256.txt.

The files are the congruent-number data of R. L. Rathbun as published by the LMFDB
(https://www.lmfdb.org/EllipticCurve/Q/CongruentNumbers), licensed CC BY-SA 4.0:

  CN.rank      one line per n = 1..10^6:  "nnnnnn<TAB>r", r the rank of E_n : y^2 = x^3 - n^2 x
  CN.MWgroup   one line per n:             "nnnnnn<TAB>[[x1,y1],[x2,y2],...]", generators of E_n(Q) mod torsion

The server ends each response after about half a minute, so large files are fetched in byte ranges and
appended until the size stops growing. The files are not part of this repository.

Usage: python scripts/fetch_lmfdb.py DIR
"""
import hashlib
import os
import sys
import time
import urllib.error
import urllib.request

URL = "https://www.lmfdb.org/EllipticCurve/Q/CongruentNumbers?filename={}"
FILES = ("CN.rank", "CN.MWgroup")
CHUNK = 64 * 2**20
HERE = os.path.dirname(os.path.abspath(__file__))


def expected():
    out = {}
    with open(os.path.join(HERE, "..", "data", "lmfdb-sha256.txt"), encoding="utf-8") as f:
        for line in f:
            if line.strip():
                digest, name = line.split()
                out[name] = digest
    return out


def fetch(name, path):
    """Append byte ranges to `path` until the server returns nothing new."""
    while True:
        have = os.path.getsize(path) if os.path.exists(path) else 0
        req = urllib.request.Request(URL.format(name), headers={
            "Range": f"bytes={have}-{have + CHUNK - 1}", "User-Agent": "congruent-numbers-certified/1.0"})
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                if have and r.status != 206:
                    raise RuntimeError(f"{name}: the server ignored the byte range (HTTP {r.status})")
                data = r.read()
        except urllib.error.HTTPError as e:
            if e.code == 416:          # range starts at the end of the file: done
                return
            raise
        if not data:
            return
        with open(path, "ab") as f:
            f.write(data)
        print(f"{name}: {have + len(data):,} bytes", flush=True)
        if len(data) < CHUNK:
            return
        time.sleep(1)


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(2**20), b""):
            h.update(block)
    return h.hexdigest()


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    want = expected()
    bad = 0
    for name in FILES:
        path = os.path.join(out, name)
        if not (os.path.exists(path) and sha256(path) == want[name]):
            fetch(name, path)
        got = sha256(path)
        ok = got == want[name]
        bad += not ok
        print(f"{name}: sha256 {'ok' if ok else 'MISMATCH ' + got}")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
