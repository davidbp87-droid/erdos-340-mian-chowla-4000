# Erdős problem #340 — Mian–Chowla greedy Sidon sequence to n = 4000 (correction: terms not new)

David Balsa <davidbp87@gmail.com> · 24 December 2026

## Problem

Let A = {1, 2, 4, 8, 13, 21, 31, 45, 66, 81, 97, …} be the greedy Sidon
(Mian–Chowla) sequence. What is its order of growth; is
|A ∩ [1,N]| ≫ N^{1/2−ε} for all ε > 0? (erdosproblems.com/340, open.)
Known: a_n ≪ n^3 (trivially a_n ≤ n^3/6 + O(n^2)); December 2026 work
improved the cubic constant (6a_{n+1} ≤ 0.9799 n^3, partial, verified
22 Dec 2026) and its certificate regenerates the first 2,000 terms with
a_2000 = 96,592,680. **Correction (25 Dec 2026, reviewer):** OEIS
A005282 has a b-file with 10,000 terms (longer than this package), so
the terms to n = 4000 below are **not new**; the earlier statement
that A005282 lists 50 terms with no b-file was wrong. SciNet recorded
a(1500) = 43,205,712.

## Finite result (independent recomputation; terms not new)

Exact greedy terms to **n = 4000**:

| n | a_n | 6a_n/n^3 |
|---|-----|----------|
| 1500 | 43,205,712 | 0.076810 |
| 2000 | 96,592,680 | 0.072445 |
| 2500 | 181,112,496 | 0.069547 |
| 3000 | 303,314,913 | 0.067403 |
| 3500 | 470,390,552 | 0.065827 |
| 4000 | **686,199,319** | **0.064331** |

a(1500) and a(2000) reproduce the previously recorded values exactly.
**Correction:** terms beyond n = 2000 are not new either — the OEIS
A005282 b-file already runs to 10,000 terms. This package is an
independent recomputation to n = 4000 only.
The full list is in terms.txt
(sha256 b50f19918d064e7e5f174a46e022acb3e13608b78bf1a63502ee33c61a0030dc).
The ratio 6a_n/n^3 keeps decreasing, consistent with a_n = o(n^3), but
this finite computation does not resolve the growth question.

Method (greedy_sidon.c): candidate x > a_{n−1} is admissible iff no
difference x − a_i lies in the existing difference set D (Sidon sums
distinct ⟺ differences distinct). D is a bitset; candidates are scanned
in increasing order with early exit (9.07·10^9 difference checks to
n = 4000, run_4000.log). An earlier run to n = 3000 (run_3000.log)
agrees on all common terms.

## Files and reproduction

- greedy_sidon.c — `gcc -O3 -o greedy greedy_sidon.c -lm && ./greedy 4000 1400000000 terms.txt`
- terms.txt, run_4000.log, run_3000.log, results.json
- verify.py — independent Python-stdlib verifier: OEIS first 50 terms,
  a(1500)/a(2000) controls, full Sidon difference check, independent
  pure-Python greedy recomputation to n = 300, negative control.
  `python3 verify.py terms.txt` → PASS (verify.log).

## Disclosure and consent

This work was produced with Muse (Meta) Spark 1.3, an AI system, with
adversarial subagent review/self-audit, authorised by David Balsa
<davidbp87@gmail.com>, who did not personally check the mathematics.
Publication consent: yes. It is not peer reviewed. Outcome: finite partial
result only — not a complete solution and not prize-eligible.

Signed: David Balsa
