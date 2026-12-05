# -*- coding: utf-8 -*-
"""T2_flavour_holonomy_scan.py —— T2：环量假说的 512 配置枚举（v2，稳健统计）

预登记（写在计算之前）：
  对象：论文 §6.4 的 512 个 ±1 方向标签配置（s^q, s^e, s^ν 各 8 种；下型取 -s^q）。
        连续参数与等级固定为锁定值。
  环量：每扇区 w = s12 + s23 - s13（沿 1->2->3->1 的和乐荷，值域 {±1,±3}）。
  统计量：chi2_7、chi2_8、max|pull|_7；按 (w_q,w_e,w_ν) 分 64 组。
  判据：
    SUPPORT  可接受集（max|pull|_7<=3）= <=2 个**完整** w 组的并，且 log 尺度 R^2>=0.8；
    REFUTE   可接受集非完整组，或覆盖 >=6 组，或 log 尺度 R^2<0.5；
    PARTIAL  其余。
  稳健性：R^2 在 log10(1+chi2_7) 上计算；另报截尾（chi2_7<=1e4）R^2。
"""
import itertools
import json
import math
import os
import sys

import numpy as np

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
PAPER_DIR = os.path.abspath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "..", "..", "..", "逻辑理论的三维形式体系", "逻辑与物理四部曲",
    "从锚定场本征模式到味结构", "fermion_search"))
sys.path.insert(0, PAPER_DIR)
import phaseQ16 as Q  # noqa: E402

RHO, W = 1.2022, np.array([1.0, 0.4529, 0.0576])
M = Q.mags(Q.RANK, RHO, W)
THETA_Q = Q.ds(M)
THETA_L, THETA_NU = 0.9588, 0.8971
OBS = [("Vus", 0.225, 0.0008), ("Vcb", 0.042, 0.0008), ("Vub", 0.0036, 0.00024),
       ("J", 3.0e-5, 0.15e-5), ("s2t12", 0.307, 0.013), ("s2t23", 0.546, 0.021),
       ("s2t13", 0.0220, 0.0007), ("dcp", 177.0/180.0, 20.0/180.0)]


def charge(s):
    return s[0] + s[1] - s[2]


def evaluate(sq, se, sn):
    Yu = Q.build_Y(Q.RATIO["u"], M, sq, THETA_Q)
    Yd = Q.build_Y(Q.RATIO["d"], M, tuple(-x for x in sq), THETA_Q)
    Ye = Q.build_Y(Q.RATIO["e"], M, se, THETA_L)
    Yn = Q.build_Y(Q.RATIO["n"], M, sn, THETA_NU)
    vals = Q.obs(Q.mixing(Yu, Yd), Q.mixing(Ye, Yn))
    pulls = [(v - e) / er for v, (_, e, er) in zip(vals, OBS)]
    chi7 = float(sum(p * p for p in pulls[:7]))
    return vals, pulls, chi7, float(chi7 + pulls[7] ** 2)


rows = []
for sq in itertools.product((1, -1), repeat=3):
    for se in itertools.product((1, -1), repeat=3):
        for sn in itertools.product((1, -1), repeat=3):
            vals, pulls, chi7, chi8 = evaluate(sq, se, sn)
            rows.append(dict(sq=list(sq), se=list(se), sn=list(sn),
                             wq=charge(sq), we=charge(se), wn=charge(sn),
                             chi7=chi7, chi8=chi8,
                             maxpull7=float(max(abs(p) for p in pulls[:7])),
                             delta=float(vals[7])))

print("== T2：512 配置环量枚举（v2）==")
lock = [r for r in rows if r["sq"] == [1, 1, -1] and r["se"] == [-1, 1, -1]
        and r["sn"] == [1, 1, -1]][0]
print("锁定：chi2_7=%.6f  max|pull|_7=%.4f  delta/pi=%.6f  w=(%+d,%+d,%+d)"
      % (lock["chi7"], lock["maxpull7"], lock["delta"], lock["wq"], lock["we"], lock["wn"]))

acc = sorted([r for r in rows if r["maxpull7"] <= 3.0], key=lambda x: x["chi7"])
print("\n可接受集 %d 个：" % len(acc))
for r in acc:
    print("  sq=%s se=%s sn=%s  w=(%+d,%+d,%+d)  chi7=%.6f  d/pi=%.6f"
          % (r["sq"], r["se"], r["sn"], r["wq"], r["we"], r["wn"], r["chi7"], r["delta"]))
print("  delta/pi 范围：[%.6f, %.6f]" % (min(r["delta"] for r in acc), max(r["delta"] for r in acc)))

# 每个可接受配置所在 w 组的全部成员
groups = {}
for r in rows:
    groups.setdefault((r["wq"], r["we"], r["wn"]), []).append(r)
print("\n可接受配置所在组的全部成员（组内检验）：")
for key in sorted({(r["wq"], r["we"], r["wn"]) for r in acc}):
    g = groups[key]
    print("  组 w=(%+d,%+d,%+d)  成员 %d 个：" % (key[0], key[1], key[2], len(g)))
    for r in sorted(g, key=lambda x: x["chi7"]):
        print("     se=%s sn=%s  chi7=%.6f  max|pull|_7=%.3f  %s"
              % (r["se"], r["sn"], r["chi7"], r["maxpull7"],
                 "可接受" if r["maxpull7"] <= 3 else ""))

# ANOVA（对数尺度 + 截尾）
logs = np.array([math.log10(1 + r["chi7"]) for r in rows])
keys = [(r["wq"], r["we"], r["wn"]) for r in rows]
ss_tot = float(((logs - logs.mean()) ** 2).sum())
ss_bet = 0.0
for key, g in groups.items():
    idx = [i for i, k in enumerate(keys) if k == key]
    ss_bet += len(idx) * (logs[idx].mean() - logs.mean()) ** 2
r2_log = ss_bet / ss_tot

trim = [r for r in rows if r["chi7"] <= 1e4]
tchi = np.array([r["chi7"] for r in trim])
tkeys = [(r["wq"], r["we"], r["wn"]) for r in trim]
ss_tot_t = float(((tchi - tchi.mean()) ** 2).sum())
ss_bet_t = 0.0
for key in set(tkeys):
    idx = [i for i, k in enumerate(tkeys) if k == key]
    ss_bet_t += len(idx) * (tchi[idx].mean() - tchi.mean()) ** 2
r2_trim = ss_bet_t / ss_tot_t if ss_tot_t > 0 else 0.0

print("\n分组：%d 组；组大小 %d..%d；总 %d" % (len(groups), min(len(g) for g in groups.values()),
                                     max(len(g) for g in groups.values()), len(rows)))
print("ANOVA（log10(1+chi2_7)）：R^2 = %.6f" % r2_log)
print("ANOVA（截尾 chi2_7<=1e4，n=%d）：R^2 = %.6f" % (len(trim), r2_trim))
print("chi2_7 分布：min=%.3f  median=%.1f  max=%.3e" % (min(r["chi7"] for r in rows),
      float(np.median([r["chi7"] for r in rows])), max(r["chi7"] for r in rows)))

n_full = sum(1 for key in {(r["wq"], r["we"], r["wn"]) for r in acc}
             if len([r for r in groups[key] if r["maxpull7"] <= 3]) == len(groups[key]))
strong = (len({(r["wq"], r["we"], r["wn"]) for r in acc}) <= 2 and n_full == 2)
verdict = ("SUPPORT（完整组并 + R^2>=0.8）" if (strong and r2_log >= 0.8) else
           "REFUTE（可接受集非完整组 / 跨>=6 组 / R^2<0.5）"
           if (n_full == 0 or len({(r["wq"], r["we"], r["wn"]) for r in acc}) >= 6 or r2_log < 0.5)
           else "PARTIAL（其余）")
print("\n可接受集：覆盖 %d 个 w 组，其中完整组 %d 个"
      % (len({(r["wq"], r["we"], r["wn"]) for r in acc}), n_full))
print("判定：%s" % verdict)

D0 = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(D0, "T2_flavour_holonomy_scan.json"), "w", encoding="utf-8") as fh:
    json.dump(dict(locked=lock, n=len(rows), acc=acc,
                   r2_log=r2_log, r2_trim=r2_trim, n_trim=len(trim),
                   n_full_groups=n_full, verdict=verdict), fh, ensure_ascii=False, indent=1)
print("saved: T2_flavour_holonomy_scan.json")
