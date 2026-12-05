# -*- coding: utf-8 -*-
r"""第二批修正：§3.5.3 三差缺口、附录 A.1、定理 4.1 条件、EW 二值说明、C-J3 标签、四重否证表述。"""
import os
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(D, '信息约束动力学初探_论文_v7.0.md')
t = open(p, encoding='utf-8').read()
n0 = len(t)

# ---------- 1) §3.5.3：三差改写为项链方向缺口 ----------
i = t.find('其中 $h_1$、$h_2$、$h_3$ 是 $v$ 的初等函数')
j = t.find('三个差的方向由具体计算给出（见附录 A）')
if i > 0 and j > i:
    new = '''这三个差的方向由符号决定。把方向统一为"项链方向"的非负缺口：

$$
4\\mathcal{JS}-4\\mathcal{H} = -4s\\,g_1(v),\\qquad
4\\mathcal{H}-\\Delta\\mathcal{S} = -4s\\,g_2(v),\\qquad
\\frac{1}{2}\\mathcal{F}_H-\\Delta\\mathcal{S} = 4s\\,g_3(v),
\\tag{3.14a}
$$

其中

$$
g_1(v) = 4\\sinh^2\\frac{v}{2}+\\cosh v\\ln\\cosh v-v\\sinh v,
\\tag{3.14b}
$$

$$
g_2(v) = v\\sinh v-4\\sinh^2\\frac{v}{2},\\qquad
g_3(v) = \\sinh^2 v\\cosh v-v\\sinh v.
\\tag{3.14c}
$$

三个缺口对 $v\\ge0$ 非负，等号仅当 $v=0$。证明的思路如下，细节见附录 A.1。

对 $g_2$：一阶导数为 $g_2'(v)=v\\cosh v-\\sinh v\\ge0$（逐项比较级数：$v\\cosh v-\\sinh v=\\sum_{k\\ge1}v^{2k+1}[1/(2k)!-1/(2k+1)!]\\ge0$），且 $g_2(0)=0$，故 $g_2\\ge0$。

对 $g_1$：二阶导数为

$$
g_1''(v) = \\cosh v\\left[1+\\ln\\cosh v-v\\tanh v\\right]+\\frac{\\sinh^2 v}{\\cosh v}.
\\tag{3.14d}
$$

方括号内的函数 $m(v)=1+\\ln\\cosh v-v\\tanh v$ 满足 $m'(v)=-v\\,\\mathrm{sech}^2v\\le0$，故 $m$ 单调递减；又 $m(\\infty)=1-\\ln2>0$，故 $m>0$。于是 $g_1''>0$；由 $g_1'(0)=g_1(0)=0$ 得 $g_1\\ge0$。

对 $g_3$：一阶导数为

$$
g_3'(v) = \\sinh v\\left(1+3\\sinh^2 v\\right)-v\\cosh v.
\\tag{3.14e}
$$

它非负等价于 $3\\cosh^2v-2\\ge v\\coth v$：左端不小于 $1+3v^2$，右端不超过 $v+v^2$（对 $0\\le v\\le1$），故成立；对 $v\\ge1$，左端不小于 $3e^{2v}/4-2$，右端不超过 $2v$，也成立。因此 $g_3\\ge0$。

三个缺口非负，即 (3.14) 的符号与项链一致：$4\\mathcal{JS}\\le4\\mathcal{H}\\le\\Delta\\mathcal{S}\\le\\frac12\\mathcal{F}_H$。逐边求和，得 (3.6)。

'''
    t = t[:i] + new + t[j:]
    print('  [OK] §3.5.3 已重写')

# 修 (3.16) 的 d_F² → F_H
t = t.replace('\\frac{1}{2}d_F^2-\\Delta\\mathcal{S} = 4s\\,h_3(v),', '\\frac{1}{2}\\mathcal{F}_H-\\Delta\\mathcal{S} = 4s\\,h_3(v),')

# ---------- 2) 附录 A.1 重写 ----------
i = t.find('## A.1 四项链三个差的具体形式与单调性')
j = t.find('## A.2')
if i > 0 and j > i:
    newA = '''## A.1 四项链三个缺口的具体形式与非负性

正文 (3.14a) 把三个差写成项链方向的非负缺口。本节给出三个缺口的导数证明。

### A.1.1 第二个缺口

$$
g_2(v) = v\\sinh v-4\\sinh^2\\frac{v}{2} = v\\sinh v-2(\\cosh v-1).
\\tag{A.1}
$$

一阶导数为

$$
g_2'(v) = \\sinh v+v\\cosh v-2\\sinh v = v\\cosh v-\\sinh v.
\\tag{A.2}
$$

由级数

$$
v\\cosh v-\\sinh v = \\sum_{k\\ge1}v^{2k+1}\\left(\\frac{1}{(2k)!}-\\frac{1}{(2k+1)!}\\right)\\ge0,
\\tag{A.3}
$$

得 $g_2'\\ge0$。由 $g_2(0)=0$，得 $g_2\\ge0$。

### A.1.2 第一个缺口

$$
g_1(v) = 4\\sinh^2\\frac{v}{2}+\\cosh v\\ln\\cosh v-v\\sinh v = 2\\cosh v-2+\\cosh v\\ln\\cosh v-v\\sinh v.
\\tag{A.4}
$$

一阶导数为

$$
g_1'(v) = 2\\sinh v+\\sinh v\\ln\\cosh v-v\\cosh v.
\\tag{A.5}
$$

二阶导数为

$$
g_1''(v) = 2\\cosh v+\\cosh v\\ln\\cosh v+\\frac{\\sinh^2 v}{\\cosh v}-\\cosh v-v\\sinh v
= \\cosh v\\,m(v)+\\frac{\\sinh^2 v}{\\cosh v},
\\tag{A.6}
$$

其中

$$
m(v) = 1+\\ln\\cosh v-v\\tanh v.
\\tag{A.7}
$$

由

$$
m'(v) = \\tanh v-\\left(\\tanh v+v\\,\\mathrm{sech}^2v\\right) = -v\\,\\mathrm{sech}^2v\\le0
\\tag{A.8}
$$

知 $m$ 单调递减。又 $m(\\infty)=1-\\ln2>0$，故 $m(v)>0$ 对一切 $v\\ge0$ 成立。于是 $g_1''>0$；由 $g_1'(0)=0$ 得 $g_1'\\ge0$，由 $g_1(0)=0$ 得 $g_1\\ge0$。

### A.1.3 第三个缺口

$$
g_3(v) = \\sinh^2 v\\cosh v-v\\sinh v.
\\tag{A.9}
$$

一阶导数为

$$
g_3'(v) = 2\\sinh v\\cosh^2v+\\sinh^3v-\\sinh v-v\\cosh v
= \\sinh v\\left(1+3\\sinh^2v\\right)-v\\cosh v.
\\tag{A.10}
$$

它非负等价于

$$
3\\cosh^2v-2\\ge v\\coth v.
\\tag{A.11}
$$

对 $0\\le v\\le1$：左端 $=1+3\\sinh^2v\\ge1+3v^2$，右端 $\\le v\\coth v\\le v(1+v)=v+v^2$（用 $\\coth v\\le1+v$，它由 $\\coth v-1=v\\tanh(v/2)\\le v$ 得到），故 (A.11) 成立。对 $v\\ge1$：左端 $=3\\cosh^2v-2\\ge\\frac34e^{2v}-2$，右端 $\\le v(1+e^{-2v})/(1-e^{-2v})\\le2v$，而 $\\frac34e^{2v}-2\\ge2v$ 对 $v\\ge1$ 成立（$v=1$ 时左端 $=3.52\\ge2$，且两端之差随 $v$ 增大）。因此 $g_3'\\ge0$；由 $g_3(0)=0$ 得 $g_3\\ge0$。

### A.1.4 三缺口的非负性小结

$g_1,g_2,g_3$ 对 $v\\ge0$ 非负，等号仅当 $v=0$。这给出项链方向的不等式

$$
4\\mathcal{JS}\\le4\\mathcal{H}\\le\\Delta\\mathcal{S}\\le\\frac12\\mathcal{F}_H,
\\tag{A.12}
$$

逐边求和即定理 3.1 的 (3.6)。

'''
    t = t[:i] + newA + t[j:]
    print('  [OK] 附录 A.1 已重写')

open(p, 'w', encoding='utf-8').write(t)
print('完成;', n0, '->', len(t))
