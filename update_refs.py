# -*- coding: utf-8 -*-
# --- 路径解析（可移植）---
import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__))
_PAPER_NAME = '信息约束动力学初探_论文_v6.0.md'
def _locate():
    for _d in (_os.getcwd(), _HERE, _os.path.dirname(_HERE), _os.path.dirname(_os.path.dirname(_HERE))):
        _p = _os.path.join(_d, _PAPER_NAME)
        if _os.path.exists(_p):
            return _p
    return _os.path.join(_os.path.dirname(_HERE), _PAPER_NAME)
_PAPER = _locate()
_BASE = _os.path.dirname(_PAPER)
# --- 路径解析结束 ---
r"""更新参考文献（准确标题 + DOI + 分节），并在正文补引用。"""
import os
base = _BASE
p = os.path.join(base, '信息约束动力学初探_论文_v6.0.md')
t = open(p, encoding='utf-8').read()
n0 = len(t)

# ---------- 1) 替换参考文献节 ----------
i = t.find('# 参考文献')
if i < 0:
    print('未找到参考文献节'); raise SystemExit
new_refs = '''# 参考文献

## 本工作内部文档

[1] 信息约束的物理系统：有条件形成（v3.1 详细版）。内部文档。（Zenodo 链接待补）

[2] F_YM_Q_v1：纤维 YM 的 Q 表述。内部文档，v1。（Zenodo 链接待补）

[3] M1：Q = g − iF 的严格定义与分解。内部文档，v1。（Zenodo 链接待补）

[4] Stage 1 / B1：二阶核分解 K = g ⊕ ω——证明、精确性与条件。内部文档，v1.0。（Zenodo 链接待补）

[5] Stage 2 / C3：8πG（响应系数）、Λ（零阶/积分常数）、Lorentz 签名。内部文档，v1.0。（Zenodo 链接待补）

[6] Stage 3 / D2：群 = ω 的自同构 / 稳定子——5 通道情形。内部文档，v1.0。（Zenodo 链接待补）

[7] 容器因果态计算（12 态 / 5 井）结果。内部文档，v1.0。（Zenodo 链接待补）

[8] V22A：v3.1「有限因子」核对——C0（12 节点 / 5 井）、M1、PLBRM。内部文档，v1.0。（Zenodo 链接待补）

## 外部文献

[9] Lovelock, D. The Einstein tensor and its generalizations. Journal of Mathematical Physics 12(3), 498–501 (1971). DOI: 10.1063/1.1665613.

[10] Provost, J. P., Vallée, G. Riemannian structure on manifolds of quantum states. Communications in Mathematical Physics 76(3), 289–301 (1980). DOI: 10.1007/BF02193559.
'''
t = t[:i] + new_refs
print('参考文献节已更新')

# ---------- 2) 正文补引用 ----------
def cite(t, anchor, mark, before=True):
    i = t.find(anchor)
    if i < 0:
        print('  [warn] 锚点未找到:', anchor[:34]); return t
    if before:
        return t[:i] + mark + t[i:]
    j = i + len(anchor)
    return t[:j] + mark + t[j:]

# [1] 第二章开头
t = cite(t, '给定能量景观与噪声强度，系统的微观演化由 Langevin 方程描述。', '[1]', before=True)
# [8] 有限因子
t = cite(t, 'lumpability 是它的一个特例，即 $L$ 的每一行是某个块上的均匀分布。', ' [8]', before=False)
# [3] 四项链
t = cite(t, '这一不等式称为四项链。', ' [3]', before=False)
# [6] 载体
t = cite(t, '载体取反对称部分：', ' [6]', before=True)
# [2] 非阿贝尔曲率
t = cite(t, '给定复化后，五维复空间上的量子几何张量为', ' [2]', before=True)
# [7] 容器
t = cite(t, '容器是一个具有十二个微观状态的马尔可夫链。', ' [7]', before=False)
# [10] Fisher=Hess
t = cite(t, '此式正是 Fisher 信息矩阵的定义。', ' [10]', before=False)
# [9] Lovelock
t = cite(t, 'Lovelock 定理说：在四维流形上', ' [9]', before=True)
# [4][5] MSR 核
t = cite(t, '核由 MSR 作用量给出。MSR 作用量为', ' [4][5]', before=True)

open(p, 'w', encoding='utf-8').write(t)
print('正文引用已补;', n0, '->', len(t))

# ---------- 3) 复检 ----------
import re
m = re.search(r'^#+\s*参考文献.*$', t, re.M)
body = t[:m.start()] if m else t
for n in range(1, 11):
    print(f'[{n}] 正文引用:', len(re.findall(r'\[%d\]' % n, body)))
