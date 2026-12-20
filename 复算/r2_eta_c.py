#!/usr/bin/env python3
"""η_c(λ) = sqrt(λ²N/z² − 2)，λ_min = z·sqrt(2/N)，反函数 λ_c(η)=z√((2+η²)/N)。
N=2000 / z=1.645（单侧 95%）。"""
import math, json
N, z = 2000, 1.645
lam_min = z * math.sqrt(2 / N)
eta_c = {lam: math.sqrt(lam * lam * N / (z * z) - 2) for lam in (0.1, 0.2, 0.5, 1.0)}
lam_c = {e: z * math.sqrt((2 + e * e) / N) for e in (0, 1, 5, 10)}
out = {"N": N, "z": z, "lam_min": lam_min, "eta_c": eta_c, "lam_c": lam_c}
print("JSON_RESULT=" + json.dumps(out))
print("EXIT=0")
