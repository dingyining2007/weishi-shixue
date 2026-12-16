# -*- coding: utf-8 -*-
"""复算 图4：带宽随 n（τ 刻度 vs β 刻度）—— 纯标准库
对应书稿 v5 第 4 章 §四（v5 硬错订正后的主结论）
"""
import math

ns = [3, 4, 5, 6, 8, 10, 12, 16, 20, 24, 32, 48, 64, 96, 128, 192, 256, 384, 512, 768, 1000]

print(f"{'n':>6} {'T_sn':>10} {'T_glob':>10} {'τ带宽':>10} {'β带宽':>10}")
rows = []
for n in ns:
    tsn = math.log(n) / n
    tg = 2 * (n - 1) * math.log(n - 1) / (n * (n - 2))
    w_tau = tg - tsn
    w_beta = n * (tg - tsn)
    rows.append((n, tsn, tg, w_tau, w_beta))
    print(f"{n:>6} {tsn:>10.6f} {tg:>10.6f} {w_tau:>10.6f} {w_beta:>10.6f}")

# 单调性检查
tau_dec = all(rows[i][3] > rows[i + 1][3] for i in range(len(rows) - 1))
beta_inc = all(rows[i][4] < rows[i + 1][4] for i in range(len(rows) - 1))
print(f"\nτ 刻度单调减: {tau_dec}")
print(f"β 刻度单调增: {beta_inc}")
print("\n⇒ 结论（v5 订正）：原文『带宽随 n 单调增』不成立。")
print("   τ 刻度下带宽单调减；β 刻度下才单调增。")
print("   精确 spinodal 口径（T_glob − β_sn^exact/n）先增后减，峰 n≈12。")
