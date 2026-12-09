# Congruent numbers up to 10^6, certified in Lean

A positive integer *n* is a **congruent number** when it is the area of a right triangle whose three sides
are rational: 6 is (3, 4, 5), 5 is (3/2, 20/3, 41/6), 1 is not (Fermat).

This package proves, in the kernel of Lean 4, that **each of the 553,177 congruent numbers n ≤ 1,000,000
is congruent**, by exhibiting its triangle. Each proof is a single evaluation of two equalities between
natural numbers and uses **no axiom at all**, not even the standard ones. Two Mathlib files carry every
such proof over to the usual definition over ℚ, and to the elliptic curve: a certificate proves that the
rank of *E_n : y² = x³ − n²x* over ℚ is not zero.

## What is proved, and what is not

| | |
|---|---|
| **Proved, Lean kernel, no axioms** | for each of the 553,177 values of *n* listed in the certificates, `IsCongruent n`: there are naturals *a, b, d > 0* and *c* with *a² + b² = c²* and *ab = 2nd²*, i.e. a right triangle with sides *a/d, b/d, c/d* and area *n*. |
| **Proved, Lean + Mathlib** (`lean-mathlib/Bridge.lean`) | `IsCongruent n → congruentNumber n`, where `congruentNumber` is the definition over ℚ of formal-conjectures, copied verbatim. Standard axioms only (`propext`, `Classical.choice`, `Quot.sound`). |
| **Proved, Lean + Mathlib** (`lean-mathlib/Torsion.lean`) | for every rational *n ≠ 0*, a point of *E_n(ℚ)* has finite order if and only if *2P = 0* (`isOfFinAddOrder_iff`); for every integer *n ≥ 1*, *n* is congruent ⟺ *E_n* has a point of infinite order ⟺ the rank of *E_n* is not 0 (`congruentNumber_iff`, `congruentNumber_iff_rank`); a certificate proves that the rank is not 0 (`rank_ne_zero_of_witness`). Standard axioms only. The mathematics is classical (Koblitz, chapter I); the proof is a short 2-adic argument on the doubling formula. |
| **Checked, not proved in Lean** | that the certified *n* are exactly the *n ≤ 10^6* whose curve *E_n : y² = x³ − n²x* has positive rank in the LMFDB data. Since *n* is congruent if and only if *E_n* has positive rank, this means the list misses no congruent number **provided those ranks are right**. |
| **Not claimed** | anything about the other 446,823 values of *n*. Saying that they are **not** congruent rests on the rank-0 computations of the source (and, in general, on Tunnell's criterion, whose converse depends on the Birch–Swinnerton-Dyer conjecture). Nothing here is a step towards BSD. |

The triangles themselves are not new: they come from the generators of *E_n* computed by Randall L.
Rathbun and published by the LMFDB. What is new is that every one of them has been checked by a proof
assistant, together with the statement that it proves.

## How a certificate is checked

A certificate is a line `n a b c d`. It is correct exactly when

    a > 0,  b > 0,  d > 0,  a·a + b·b = c·c,  a·b = 2·n·d·d.

Nothing about elliptic curves is needed to check it. Two checkers do so independently:

* `scripts/check_certificates.py` reads the file with Python integers. It shares no code with the
  script that wrote it, and it never looks at a curve.
* The Lean kernel evaluates the same conditions in `PartNNN.lean`, one theorem per
  certificate. `scripts/check_lean.sh` requires exit code 0 and no error. It also requires the
  definition block to be byte for byte the one in `lean/Witness.lean`, and one line
  `does not depend on any axioms` for every theorem in the file.

The largest certificate has a hypotenuse numerator of 35,259 decimal digits (n = 958,957).

## Contents

| Path | What |
|---|---|
| `lean/Witness.lean` | the definition and three examples (6, 5, Zagier's 157) |
| `lean-mathlib/Bridge.lean` | the bridge to the definition over ℚ (Mathlib) |
| `lean-mathlib/Torsion.lean` | the torsion of *E_n*, and congruent ⟺ positive rank (Mathlib) |
| `lean/sample/Part000.lean` | the certificates for *n ≤ 1000*, as Lean |
| `data/sample-certificates.tsv` | the same certificates as text |
| `data/summary.json` | counts of the full run |
| `data/lmfdb-sha256.txt` | the hashes of the two source files |
| `scripts/` | download, build, check |
| [release v1.0.0](https://github.com/joelcanary/congruent-numbers-certified/releases/tag/v1.0.0) | `certificates.tsv.gz` (all 553,177; 1.26 GB uncompressed), `lean-certificates.tar.gz` (the 111 Lean files) and the log of their check; hashes in `data/certificates-sha256.txt` |

## Reproduce

```sh
python scripts/fetch_lmfdb.py lmfdb                      # about 810 MB; checks the SHA-256 hashes
python scripts/make_certificates.py lmfdb out            # certificates.tsv and summary.json
python scripts/check_certificates.py out/certificates.tsv --rank lmfdb/CN.rank --count 553177
python scripts/make_lean.py out/certificates.tsv out/lean 5000
sh scripts/check_lean.sh out/lean                        # one Lean process at a time; see check_lean.log
```

The release has the result of the second and fourth commands. Each Lean file takes seconds and stays under about 1.5 GB of memory. The Lean files of the full run take
about 1.2 GB on disk, which is why they are in the release and not in the repository, which only has the sample (*n ≤ 1000*).

## Sources and licenses

* Data: the LMFDB Collaboration, *The L-functions and modular forms database*, congruent number curves,
  data of Randall L. Rathbun, https://www.lmfdb.org/EllipticCurve/Q/CongruentNumbers, CC BY-SA 4.0. The
  certificates and the generated Lean files are derived from it and are released under CC BY-SA 4.0
  (`LICENSE-DATA.md`).
* The definition `congruentNumber` in `lean-mathlib/Bridge.lean` and `Torsion.lean` is copied from
  google-deepmind/formal-conjectures (Apache License 2.0, `LICENSES/Apache-2.0.txt`).
* Code: MIT (`LICENSE`): `scripts/`, `tests/` and the hand-written Lean files `lean/Witness.lean`,
  `lean-mathlib/Bridge.lean` and `lean-mathlib/Torsion.lean`, except the definition `congruentNumber`. The Lean and Python code was written with Claude Code (Claude Opus 5.5).
* Background: J. B. Tunnell, *A classical Diophantine problem and modular forms of weight 3/2*,
  Invent. Math. 72 (1983), 323–334, [doi:10.1007/BF01389327](https://doi.org/10.1007/BF01389327);
  N. Koblitz, *Introduction to Elliptic Curves and Modular Forms*, 2nd ed., Springer GTM 97 (1993),
  [doi:10.1007/978-1-4612-0909-6](https://doi.org/10.1007/978-1-4612-0909-6).
* Earlier lists: G. Kramarz, *All congruent numbers less than 2000*, Math. Ann. 273 (1986), 337–340,
  [doi:10.1007/BF01451411](https://doi.org/10.1007/BF01451411); K. Noda and H. Wada, *All congruent numbers less than
  10000*, Proc. Japan Acad. Ser. A 69 (1993), 175–178, [doi:10.3792/pjaa.69.175](https://doi.org/10.3792/pjaa.69.175);
  F. R. Nemenzo, *All congruent numbers less than 40000*, Proc. Japan Acad. Ser. A 74 (1998), 29–31,
  [doi:10.3792/pjaa.74.29](https://doi.org/10.3792/pjaa.74.29), who obtains all congruent numbers below 42553. Assuming
  the Birch and Swinnerton-Dyer conjecture, W. B. Hart, G. Tornaría and M. Watkins, *Congruent number theta coefficients
  to 10^12*, ANTS IX, LNCS 6197 (2010), 186–200,
  [doi:10.1007/978-3-642-14518-6_17](https://doi.org/10.1007/978-3-642-14518-6_17), list them up to 10^12. Our list up
  to 10^6 adds a checked triangle for each one, not new congruent numbers.
* In Lean, the torsion of `E_n` was proved first, independently, by D. K. Angdinata in
  [LeanBridge](https://github.com/CBirkbeck/LeanBridge) (`CongruentNumber/Torsion.lean`, 29 October 2026).
* Related: 1 is not congruent was proved in Lean by others
  (see [formal-conjectures#7909](https://github.com/google-deepmind/formal-conjectures/pull/7909)). For certificates of
  rank ≥ r of an elliptic curve, see Bhavik Mehta's [EllipticCurveRank](https://github.com/b-mehta/EllipticCurveRank).
* Next step: lower bounds for the rank (at least 2 for the 229 values of *n* ≤ 3000 of LMFDB rank at least 2, at least 3
  for three of them), proved in Lean in [congruent-number-curves-lean](https://github.com/joelcanary/congruent-number-curves-lean),
  registered in Palomar as [PALOMAR-2026-12-04-000045](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-04-000045).
