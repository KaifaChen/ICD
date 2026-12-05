# -*- coding: utf-8 -*-
r"""按语料更正 §7 的两能标（S7：μ_GUT=M_P e^{-7.2534}=8.641e15 (−13.6%)；μ_EW=M_P e^{-38.4121}=253.81 (+3.1%)）。"""
import os
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(D, '信息约束动力学初探_论文_v7.0.md')
t = open(p, encoding='utf-8').read()
n0 = len(t)

# 找到 7.4 节的检验段并替换
i = t.find('## 7.4 两个能标的计算')
j = t.find('## 7.5')
if i > 0 and j > i:
    new = '''## 7.4 两个能标的计算

### 7.4.1 输入与过程

计算的输入是第五章的内容结构给出的逐边参数 $\\chi_e$。把 $\\chi_e$ 代入标度律

$$
\\ln\\frac{M_P}{\\mu} = \\sqrt{\\sum_e\\arcsin^2\\chi_e} \\equiv D,
\\tag{7.1}
$$

取 $\\mu = M_P e^{-D}$。

### 7.4.2 结果（按语料 S7 的 FR 读法重算）

语料给出两个容器的 $D$ 值与对应能标：

$$
D_{\\mathrm{GUT}} = 7.2534 \\Rightarrow \\mu_{\\mathrm{GUT}} = M_P e^{-7.2534} = 8.641\\times10^{15}\\ \\mathrm{GeV},
\\tag{7.2a}
$$

$$
D_{\\mathrm{EW}} = 38.4121 \\Rightarrow \\mu_{\\mathrm{EW}} = M_P e^{-38.4121} = 253.81\\ \\mathrm{GeV}.
\\tag{7.2b}
$$

与观测的对照：GUT 能标相对 $10^{16}$ GeV 偏差 $-13.6\\%$；弱电能标相对 $246.22$ GeV 偏差 $+3.1\\%$。

### 7.4.3 此前的错误

v6.0 的 (7.3) 与 (7.4) 曾写"$\\sqrt{\\mu_{\\mathrm{EW}}/\\mu_{\\mathrm{GUT}}}=0.1863$"与"$+0.788\\%$"。这两个数字都错：按 (7.1)，$\\mu_{\\mathrm{EW}}/\\mu_{\\mathrm{GUT}}=e^{-31.16}\\approx3\\times10^{-14}$，其平方根为 $1.7\\times10^{-7}$，不是 $0.1863$。正确的对照是上面按 $D$ 值给出的 $-13.6\\%$ 与 $+3.1\\%$（语料 S7 原文）。本版已更正。

### 7.4.4 结果的地位

两能标的数值依赖两个容器的 $D$ 值（$7.2534$ 与 $38.4121$），而 $D$ 由内容结构的逐边参数给出。因此这两能标是"给定内容结构"下的输出，不是无参数预言。语料自己标注为 $[\\text{算}\\cdot\\text{given }W]$ 级别。

'''
    t = t[:i] + new + t[j:]
    print('§7.4 已按语料重写')
else:
    print('未找到 §7.4', i, j)

open(p, 'w', encoding='utf-8').write(t)
print('完成;', n0, '->', len(t))
