# -*- coding: utf-8 -*-
r"""更新「内容→容器」报告：① 的证据升级（语料边表 = Q5 的直接证据）。"""
p = r'E:\LOGIC AI\_集成推导\信息约束动力学\内容到容器_执行结果_v1.0.md'
t = open(p, encoding='utf-8').read()

old = '语料 `AA1_H-Lambda检验.py` 原文："容器 A：32 态（5 位超立方体，$\\Lambda^\\bullet\\mathbb C^5$），$E=80$"。'
new = '''语料脚本的**边表**直接确认（不是只有计数对上）：

- `L5_agent58_质控.py`：`# hypercube Q5: V=32, E=80`；`for x in range(32): for b in range(5): y = x ^ (1 << b)`——**边 = 翻转一个位**；
- `A4_反例扫描.py`：`build_hypercube(nbits, eps, theta)`——容器由超立方体构造；
- `R2_geo_container.py`：`32 态容器（Λ•C^5 超立方体, E=eps|S|, 反称耦合 c=pi/2）`；
- `P_长度定理_数值.py`：`5 位超立方体（32 态，80 边）`；
- `AA1_H-Lambda检验.py` 原文："容器 A：32 态（5 位超立方体，$\\Lambda^\\bullet\\mathbb C^5$），$E=80$"；
- `R8_重核容量.py`：`k-bit 超立方体容器：V=2^k 态，E=k*2^(k-1) 条无向边`。

⇒ **容器 A 的边表就是 $Q_5$：顶点 = 5 位的占据数，边 = $x\\mapsto x\\oplus(1\\ll b)$（翻转一个模）。**'''
print('锚:', old in t)
t = t.replace(old, new, 1)
open(p, 'w', encoding='utf-8').write(t)
print('已更新; 字符:', len(t))
