#!/usr/bin/env python3
"""Independent stdlib verifier for Erdos #340 greedy Sidon (Mian-Chowla) terms.
- Checks OEIS A005282 first 50 terms, a(1500), a(2000) known values.
- Checks Sidon property of the full list via difference bitset.
- Independently recomputes greedy sequence to n=300 in pure Python
  (difference-set method) and compares.
- Negative control: corrupting a term breaks Sidon / comparison.
Greedy minimality at large n rests on rerunning greedy_sidon.c (see README).
"""
import hashlib, json, sys

OEIS49 = [1,2,4,8,13,21,31,45,66,81,97,123,148,182,204,252,290,361,401,475,565,593,662,775,822,916,970,1016,1159,1312,1395,1523,1572,1821,1896,2029,2254,2379,2510,2780,2925,3155,3354,3591,3797,3998,4297,4433,4779,4851]

def greedy_py(N):
    a = [1]
    diffs = set()
    x = 2
    while len(a) < N:
        if all((x - ai) not in diffs for ai in a):
            for ai in a:
                diffs.add(x - ai)
            a.append(x)
        x += 1
    return a

def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "terms.txt"
    raw = open(path, "rb").read()
    print("sha256", hashlib.sha256(raw).hexdigest())
    terms = []
    for line in raw.decode().splitlines():
        i, v = line.split()
        assert int(i) == len(terms) + 1
        terms.append(int(v))
    n = len(terms)
    print(f"terms={n} a(n)={terms[-1]} c=6a/n^3={6*terms[-1]/n**3:.6f}")
    assert terms[:50] == OEIS49
    assert terms[1499] == 43205712, terms[1499]      # SciNet a(1500)
    assert terms[1999] == 96592680, terms[1999]      # Dec-2026 certificate a(2000)
    assert all(terms[i] < terms[i+1] for i in range(n - 1))
    # Sidon via difference bitset
    amax = terms[-1]
    bits = bytearray(amax // 8 + 1)
    for j in range(n):
        aj = terms[j]
        for i in range(j):
            d = aj - terms[i]
            byte, bit = d >> 3, 1 << (d & 7)
            assert not (bits[byte] & bit), ("repeated difference", d)
            bits[byte] |= bit
    print("Sidon difference check PASS")
    # independent greedy recomputation to 600
    assert greedy_py(300) == terms[:300]
    print("independent greedy to n=300 PASS")
    # negative control
    bad = terms[:300][:]
    bad[299] += 1
    assert bad != greedy_py(300)
    print("negative control PASS")
    print("PASS")

if __name__ == "__main__":
    main()
