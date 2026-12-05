# -*- coding: utf-8 -*-
r"""重写附录 E.3：用一条干净的链取代旧的错误推导。
   正确链（2D Kähler）：(ImQ)²=det g ⇒ tr Q² = tr g² + 2det g = (tr g)²。
"""
import os
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(D, '信息约束动力学初探_论文_v7.0.md')
t = open(p, encoding='utf-8').read()

i = t.find('## E.3 不定性的几何含义')
j = t.find('## E.4')
if i < 0 or j < i:
    print('未找到 E.3'); raise SystemExit

new = '''## E.3 迹恒等式的几何含义

矩阵量子几何张量的迹恒等式在二维参数空间有一条特别简洁的形式。

第一步，由 Kähler 关系 (D.26)，

$$
(\\mathrm{Im}\\,Q)^2 = \\det g.
\\tag{E.11}
$$

第二步，二维对称矩阵的迹恒等式：

$$
\\mathrm{tr}\\,g^2 = (\\mathrm{tr}\\,g)^2 - 2\\det g.
\\tag{E.12}
$$

第三步，把前两步代入 E.8（$\\mathrm{tr}\\,Q^2=\\mathrm{tr}\\,g^2+2(\\mathrm{Im}\\,Q)^2$），得

$$
\\mathrm{tr}\\,Q^2 = (\\mathrm{tr}\\,g)^2 - 2\\det g + 2\\det g = (\\mathrm{tr}\\,g)^2.
\\tag{E.12a}
$$

因此在二维 Kähler 情形，矩阵量子几何张量的迹平方恰好等于度规迹的平方。

对单量子比特，$\\mathrm{tr}\\,g = g_{\\theta\\theta}+g_{\\varphi\\varphi} = \\frac14+\\frac14\\sin^2\\theta$，故

$$
\\mathrm{tr}\\,Q^2 = \\frac{1}{16}\\left(1+\\sin^2\\theta\\right)^2 = \\frac{1}{16}+\\frac{\\sin^2\\theta}{8}+\\frac{\\sin^4\\theta}{16}.
\\tag{E.13}
$$

这一量在 $\\theta=0$（北极）时为 $1/16$，在 $\\theta=\\pi/2$（赤道）时为 $1/4$，恒为正。此前的版本写 $\\frac14-\\frac{3}{16}\\sin^2\\theta$（$\\theta=\\pi/2$ 给 $1/16$），与数值不符，现已更正。

需要再次强调：这里的"恒正"属于**矩阵 QGT**；语料中"不定型 $\\mathrm{Tr}\\,Q^2=R^2-I^2$"说的是**逐边标量** $Q_{\\rm edge}$（E.2 末已说明）。两者是不同对象。

'''
t = t[:i] + new + t[j:]
open(p, 'w', encoding='utf-8').write(t)
print('E.3 已重写; 总字符:', len(t))
