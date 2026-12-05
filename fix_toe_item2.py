# -*- coding: utf-8 -*-
r"""修正 TOE 机会清单中"费米子与手征=无路线"的判定。"""
p = r'E:\LOGIC AI\_集成推导\信息约束动力学\TOE问题清单与剩余机会_v1.0.md'
t = open(p, encoding='utf-8').read()
n0 = len(t)
old = '| 2 | 费米子与手征 | 无费米子；$16$ 是一代（超荷 ✓）但只是表示论巧合；NCG 代数级**封存** | 图指标（$Q_5$ 的 Betti 数给 27，非 3）；无其他路线 | — | — | **无路线** |'
new = '| 2 | 费米子与手征 | **部分解决**（语料 `P2_P5_群与手征_判定`、`结果_NCG公理检验`、`R_no_go_ledger`）：内部 $\\mathbf{16}$ 复表示 ✓、群 $PU(5)$ 三源 ✓、表示层手征（4D Weyl$\\times\\mathbf{16}$）✓、手征剩余一个数（$U(1)$ 混合角）✓；NCG 机器封存（0/101 公理检验；型-A 定理） | ① 4D 自旋结构接口（两副本 $\\mathbb Z_2$，1–2 周）；② $U(1)$ 混合角已由味结构关系 C 给出（$\\theta_W=\\arctan(\\sin^2\\theta_{23})$，$0.099\\%$）；③ 前公理化 SO(10)（1 周） | 见右 | 低–中 | **有路线（部分解决）** |'
print('锚:', old in t)
t = t.replace(old, new, 1)
open(p, 'w', encoding='utf-8').write(t)
print('完成;', n0, '->', len(t))
