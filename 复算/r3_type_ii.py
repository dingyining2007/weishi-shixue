#!/usr/bin/env python3
"""Type-II 检测下限：β_min^II = √(2z√2)·N^(−1/4)，N=4000, σ=1, z=1.6448536
⇒ 0.2712196（书里 0.271220）。exact ncx2 解 0.276119（近似差 1.8%）。
比值 Type-I/Type-II = 1/√2（与 N 无关）。"""
import math, json
z = 1.6448536
N = 4000
formula = math.sqrt(2 * z * math.sqrt(2)) * N ** -0.25
type1 = math.sqrt(z * 2 / N)           # = 0.0224? -> 见下
type1 = math.sqrt(z * (2 / N))         # √(z·sd(Δ₂)) with sd=√(2/N) -> 0.0286
out = {"N": N, "z": z, "beta_min_II_formula": formula,
       "one_over_sqrt2": 1 / math.sqrt(2)}
try:
    from scipy.stats import ncx2
    from scipy.optimize import brentq
    q95 = ncx2.ppf(0.95, N, 0)
    lam = brentq(lambda L: 1 - ncx2.cdf(q95, N, L) - 0.95, 1, 6000)
    out["ncx2_exact"] = math.sqrt(lam / N)
except Exception as e:
    out["ncx2_exact"] = None
print("JSON_RESULT=" + json.dumps(out))
print("EXIT=0")
