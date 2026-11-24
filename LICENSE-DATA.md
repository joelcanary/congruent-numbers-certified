# Data license: CC BY-SA 4.0

The certificates (`data/sample-certificates.tsv`, and the full `certificates.tsv` that the scripts rebuild) and the Lean
files generated from them (`lean/sample/`, and the full set) are derived from the
congruent-number data of Randall L. Rathbun published by the LMFDB, whose data is licensed under the
[Creative Commons Attribution-ShareAlike 4.0 International License](https://creativecommons.org/licenses/by-sa/4.0/).
They are therefore released under the same license, CC BY-SA 4.0.

Attribution for the source:

> The LMFDB Collaboration, *The L-functions and modular forms database*, congruent number curves,
> data of Randall L. Rathbun, https://www.lmfdb.org/EllipticCurve/Q/CongruentNumbers (files
> `CN.rank` and `CN.MWgroup`; their SHA-256 hashes are in `data/lmfdb-sha256.txt`).

What changed from the source: for each n of positive rank, the first listed generator of E_n was turned
into an integer right triangle of area n (see `scripts/make_certificates.py`) and written out as a
certificate line and as a Lean theorem. The ranks and the other generators are not redistributed.
