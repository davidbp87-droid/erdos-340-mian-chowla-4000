# Submission: Erdős problem #340 — Mian–Chowla terms to n = 4000, a_4000 = 686,199,319

David Balsa <davidbp87@gmail.com>

Problem #340 asks the growth order of the greedy Sidon (Mian–Chowla)
sequence (open). Prior recorded values: a(1500) = 43,205,712 (SciNet),
a(2000) = 96,592,680 (December 2026 certificate); OEIS A005282 has
50 terms and no b-file.

New finite result: exact terms to n = 4000, with
a_2500 = 181,112,496, a_3000 = 303,314,913, a_3500 = 470,390,552 and
**a_4000 = 686,199,319** (6a_4000/4000^3 = 0.064331, decreasing).
Computation: difference-bitset greedy scan in C (9.07·10^9 checks),
reproducing a(1500) and a(2000) exactly; two runs (to 3000 and 4000)
agree on common terms. This is finite data only; the growth question
remains open.

Intended repository: https://github.com/davidbp87-droid/erdos-340-mian-chowla-4000 — creation was rate-limited by GitHub on 24 Dec 2026 ("created too many repositories, too quickly"), so at submission time this package is local (publish-340/) pending upload. Contains greedy_sidon.c, the full
term list with sha256, logs, results.json and an independent
Python-stdlib verifier (verify.py) with negative controls; clean-copy PASS.

Novelty: dated searches 24 Dec 2026 (erdosproblems.com, OEIS incl.
b-file, Zenodo/DataCite) found no terms beyond n = 2000.

## Disclosure and consent

This work was produced with Muse (Meta) Spark 1.3, an AI system, with
adversarial subagent review/self-audit, authorised by David Balsa
<davidbp87@gmail.com>, who did not personally check the mathematics.
Publication consent: yes. It is not peer reviewed. Outcome: finite partial
result only — not a complete solution and not prize-eligible.

Signed: David Balsa
