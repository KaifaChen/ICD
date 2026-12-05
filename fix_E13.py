# -*- coding: utf-8 -*-
r"""修正附录 E 的 E.13 与 θ=π/2 段。"""
import os
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(D, '信息约束动力学初探_论文_v7.0.md')
t = open(p, encoding='utf-8').read()

old = '''$$
\\mathrm{tr}\\,Q^2 = \\frac{1}{4} - \\frac{3}{16}\\sin^2\\theta.
\\tag{E.13}
$$

这一量在 $\\theta = 0$（北极）时为正，在 $\\theta = \\pi/2$（赤道）时为 $1/4 - 3/16 = 1/16$，仍为正。对一般的二维量子几何，不定性出现在 $R < I$ 的情形。'''
new = '''$$
\\mathrm{tr}\\,Q^2 = \\mathrm{tr}\\,g^2 + 2(\\mathrm{Im}\\,Q)^2 = \\frac{1}{16} + \\frac{\\sin^4\\theta}{16} + \\frac{\\sin^2\\theta}{8}.
\\tag{E.13}
$$

这一量在 $\\theta=0$（北极）时为 $1/16$，在 $\\theta=\\pi/2$（赤道）时为 $1/16 + 1/16 + 1/8 = 1/4$，恒为正。此前的版本写 $1/4 - 3\\sin^2\\theta/16$，在 $\\theta=\\pi/2$ 时给 $1/16$，与数值不符，现已更正。'''
if old in t:
    t = t.replace(old, new)
    open(p, 'w', encoding='utf-8').write(t)
    print('E.13 已修正; 总字符:', len(t))
else:
    print('未找到 E.13 段')
