# -*- coding: utf-8 -*-
r"""论文 §6.4.2：补多通道求值点与"单通道是模型"。"""
p = r'E:\LOGIC AI\_集成推导\信息约束动力学\信息约束动力学初探_论文_v7.0.md'
t = open(p, encoding='utf-8').read()
n0 = len(t)
old = '下一步（决定性）。 要从 Stage1 的 $H=G+\\Omega\\partial_t$ 出发，计算 EH 核的 $k^0$ 矩，看它是 $G$ 的哪个投影。若用单通道，则 AdS；若用全核，则 $\\Lambda$ 可正。这是本文的开放问题之一。'
new = '''求值点的依赖。 语料进一步指出，$\\Lambda$ 的符号还取决于 $G$ 在哪个点求值（`多通道计算_Lambda取决于求值点_v1.0.md`）：在井（真空）处 $G$ 正定、$c_0>0$、$\\Lambda$ 为 AdS；在非凸点（对称点或势垒）处 $G$ 不定或负、$c_0$ 可负、$\\Lambda$ 可正。语料同时明确，单通道是"模型"（`Stage2_C3` 称"单通道标量模型"），框架自身的结构是五维多通道（`Stage3_D2`：$V=\\mathbb R^5$）。因此 AdS 锁是单通道模型内的结论，全多通道核的符号仍未定。

下一步（决定性）。 要从 Stage1 的 $H=G+\\Omega\\partial_t$ 出发，计算 EH 核的 $k^0$ 矩，看它是 $G$ 的哪个投影。若用单通道，则 AdS；若用全核，则 $\\Lambda$ 可正。这是本文的开放问题之一。'''
print('锚:', old in t)
t = t.replace(old, new, 1)
open(p, 'w', encoding='utf-8').write(t)
print('完成;', n0, '->', len(t))
