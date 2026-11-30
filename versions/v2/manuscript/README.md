# Beri and Zelinsky's questions on the Norton and Kalita–Saikia thresholds

Build the PDF with `tectonic note.tex` (Tectonic 0.17.0), or run `pdflatex note.tex` twice in a LaTeX installation with Latin Modern and `xurl`. The bibliography is included in `note.tex`.

Run `python3 verify.py` with Python 3.10 or newer. It certifies the third-prime example by exact fractions, compares the ordinary and quadratic crossings for all 168 starting primes below 1,000, and compares the ordinary and fourth-power crossings over that same range. The finite comparisons use outward-rounded rational bounds and integer arithmetic.

The written proof gives the inverse-power gap theorem and covers all starting primes at least 1,000 for strict inequality in the quadratic case. The declaration `BeriZelinskyQuestion6.result` in the [pinned Lean source](https://github.com/the-omega-institute/trureturing/blob/0778ee30d280e7c3fe1478be86326ce6d4ca4168/D5/S3/Arith/Abundancy/BeriZelinskyQuestion6.lean#L896) establishes `a(n) − KS(n) → +∞`.

The note is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
