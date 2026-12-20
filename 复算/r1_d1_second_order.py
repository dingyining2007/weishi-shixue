#!/usr/bin/env python3
"""式(3) 复算：Q=P（中心化投影），u=1/n·1 ∈ ker P，v ∈ ker K 且 1ᵀv=0
⇒ q(u+εv)−q(u) = 2ε·uᵀPv + ε²·vᵀPv，一阶项 = 0、二阶项 = ε²（精确）。
seed=20261217 / n=8 / m=6。"""
import numpy as np, json
rng = np.random.default_rng(20261217)
n, m = 8, 6
P = np.eye(n) - np.ones((n, n)) / n
u = np.full(n, 1 / n)
K = rng.normal(size=(m, n))
_, _, Vt = np.linalg.svd(K)
Z = Vt[m:].T                       # ker K 的正交基
w = Z.T @ np.ones(n)               # 在 ker K 内再要求 1ᵀv=0
c = np.array([-w[1], w[0]]) / np.linalg.norm(w)
v = Z @ c; v /= np.linalg.norm(v)
q = lambda x: float(x @ P @ x)
eps = 0.02
out = {
 "Kv_norm": float(np.linalg.norm(K @ v)),
 "oneTv": float(abs(v.sum())),
 "uTPv": float(u @ P @ v),
 "vTPv": float(v @ P @ v),
 "qdiff": q(u + eps * v) - q(u),
 "eps2": eps * eps,
 "match": bool(abs(q(u + eps*v) - q(u) - eps*eps) < 1e-15),
}
print("JSON_RESULT=" + json.dumps(out))
print("EXIT=0")
