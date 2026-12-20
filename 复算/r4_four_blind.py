#!/usr/bin/env python3
"""四盲之一 W3：反对称分量对 zᵀQz 的贡献恒 0（残差机器零）。
一行证明：zᵀAz = (zᵀAz)ᵀ = zᵀAᵀz = −zᵀAz ⇒ 2zᵀAz=0。"""
import numpy as np, json
rng = np.random.default_rng(0)
n = 8
A = rng.normal(size=(n, n)); A = (A - A.T) / 2
z = rng.normal(size=n)
r3 = float(abs(z @ A @ z))
Q = rng.normal(size=(n, n)); Qsym = (Q + Q.T) / 2; Qanti = (Q - Q.T) / 2
r4 = float(abs(z @ Q @ z - z @ Qsym @ z))
out = {"zTAz": r3, "zTQz_vs_sym": r4, "residuals_machine_zero": bool(r3 < 1e-15 and r4 < 1e-15)}
print("JSON_RESULT=" + json.dumps(out))
print("EXIT=0")
