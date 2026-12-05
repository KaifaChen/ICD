# -*- coding: utf-8 -*-
r"""修复批次 1：复制 v6.0 为 v7.0，并修 A2（项链末环）、A3（无鬼符号）、A4（Fisher=Hess 符号）。"""
import shutil, os
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = os.path.join(D, '信息约束动力学初探_论文_v6.0.md')
dst = os.path.join(D, '信息约束动力学初探_论文_v7.0.md')
shutil.copyfile(src, dst)
t = open(dst, encoding='utf-8').read()
n0 = len(t)
def rep(t, a, b, count=1):
    if a not in t:
        print('  [MISS]', a[:50]); return t
    print('  [OK]', a[:44])
    return t.replace(a, b, count)

# ================= A2：项链末环 =================
# 1) 定理陈述
t = rep(t,
 '定理 3.1。设 $W$ 为非负矩阵，$a$ 与 $b$ 如上定义。则对每一条边有\n\n$$\n4\\mathcal{JS} \\le 4\\mathcal{H} \\le \\Delta\\mathcal{S} \\le \\frac{1}{2}d_F^2.\n\\tag{3.6}\n$$\n\n这一不等式称为四项链。',
 '定理 3.1。设 $W$ 为非负矩阵，$a$ 与 $b$ 如上定义。则对每一条边有\n\n$$\n4\\mathcal{JS} \\le 4\\mathcal{H} \\le \\Delta\\mathcal{S}.\n\\tag{3.6}\n$$\n\n这一不等式称为三项链。原来的四项链中还有第四环 $\\Delta\\mathcal{S}\\le\\frac12d_F^2$，但该环只在 $v$ 较小时成立：$\\Delta\\mathcal{S}$ 随 $v$ 无界增长，而 Fisher 距离的平方 $\\frac12d_F^2\\le\\pi^2/2$ 有上界，故 $v\\gtrsim0.8$ 时第四环不成立。因此本文只主张三项链。')

# 2) Fisher 距离公式
t = rep(t,
 '第四个是 Fisher 项。Fisher 距离刻画两个分布之间的统计距离。记 $\\chi = \\tanh v$，则两符号分布的 Fisher-Rao 距离为 $d_F = 2\\arcsin|\\chi|$。计算得\n\n$$\n\\frac{1}{2}d_F^2 = 4s\\sinh^2 v\\cosh v.\n\\tag{3.13}\n$$',
 '第四个是 Fisher 项。Fisher 距离刻画两个分布之间的统计距离。记 $\\chi = \\tanh v$，则两符号分布的 Fisher-Rao 距离为 $d_F = 2\\arcsin|\\chi|$。因此\n\n$$\n\\frac{1}{2}d_F^2 = 2\\arcsin^2(\\tanh v).\n\\tag{3.13}\n$$\n\n注意：此量与 $s$ 无关，且满足 $\\frac12d_F^2\\le\\frac{\\pi^2}{2}$。此前的版本把该项写成 $4s\\sinh^2v\\cosh v$，该式在 $v$ 增大时无界，并非 Fisher 距离（例如 $s=0.4$、$v=2$ 时给 $79.18$，超过上限 $4.935$），现已更正。')

# 3) 三个差：修正 A1（系数与括号）
t = rep(t,
 '$$\n4\\mathcal{JS}-4\\mathcal{H} = 8s\\,h_1(v),\n\\tag{3.14}\n$$',
 '$$\n4\\mathcal{JS}-4\\mathcal{H} = 4s\\left[v\\sinh v-\\cosh v\\ln\\cosh v-4\\sinh^2\\frac{v}{2}\\right],\n\\tag{3.14}\n$$')

# 4) 等号条件与检验段
t = rep(t,
 '三个差非负，说明三个不等式逐边成立。逐边求和，得 (3.6)。',
 '三个差的方向由具体计算给出（见附录 A）。$4\\mathcal{JS}-4\\mathcal{H}\\le0$ 与 $4\\mathcal{H}-\\Delta\\mathcal{S}\\le0$ 说明 $4\\mathcal{JS}\\le4\\mathcal{H}\\le\\Delta\\mathcal{S}$。逐边求和，得 (3.6)。')

# ================= A3：无鬼符号 =================
# 5) 作用量加负号
t = rep(t,
 '$$\nS = \\int d^dx\\sqrt{-g}\\,V(W),\n\\tag{4.8}\n$$',
 '$$\nS = -\\int d^dx\\sqrt{-g}\\,V(W).\n\\tag{4.8}\n$$\n\n此处取负号。原因见 §4.5：取正号会使二阶变分的动能项为负，导致 Hamiltonian 无下界（鬼）。取负号后动能项为正，且质量谱不变。')

# 6) 二阶变分公式
t = rep(t,
 '$$\nS_2 = \\frac{V_0}{2}\\int d^dx\\left[-(\\dot\\xi)^2+(\\nabla\\xi)^2\\right].\n\\tag{4.14}\n$$',
 '$$\nS_2 = -\\frac{V_0}{2}\\int d^dx\\left[-(\\dot\\xi)^2+(\\nabla\\xi)^2\\right] = \\frac{V_0}{2}\\int d^dx\\left[(\\dot\\xi)^2-(\\nabla\\xi)^2\\right].\n\\tag{4.14}\n$$\n\n动能项的系数为 $+\\frac{V_0}{2}>0$。无鬼的判据是动能项系数为正，而不是 $S_2$ 本身为正（$S_2$ 是像波方程那样的不定型，其符号随模式而变）。')

# 7) 无鬼定理陈述
t = rep(t,
 '定理 4.2（横模无鬼）。设背景为仿射映射，$V_0 > 0$。则六个横模的二阶变分为正，即不存在动力学鬼。',
 '定理 4.2（横模无鬼）。设背景为仿射映射，$V_0 > 0$，作用量取 (4.8) 的负号形式。则六个横模的动能项系数为正，即不存在动力学鬼。')

# 8) 4.5.5 结论段
t = rep(t,
 '由于 $V_0 > 0$，得 $S_2 > 0$。',
 '由于 $V_0 > 0$，动能项系数为正。注意：不能把 $S_2>0$ 作为无鬼判据——$S_2$ 在洛伦兹号差下是不定型的；判据是动能项系数（即 $\\dot\\xi^2$ 的系数）为正。')

# ================= A4：Fisher=Hess 符号 =================
t = rep(t,
 '定理 6.1（Fisher 等于 Hess）。对指数族分布，Fisher 信息矩阵等于自由能的 Hessian，即 (6.3)。',
 '定理 6.1（Hess 等于负 Fisher）。对指数族分布，自由能 $F=-\\ln Z$ 的 Hessian 等于负的 Fisher 信息矩阵，即 $\\partial^2F/\\partial\\theta^a\\partial\\theta^b=-g_{ab}$。')

t = rep(t,
 '此式正是 Fisher 信息矩阵的定义（推导见附录 D.2）。',
 '此式等于负的 Fisher 信息矩阵（Fisher 信息矩阵为 $\\langle T_aT_b\\rangle-\\langle T_a\\rangle\\langle T_b\\rangle$）。因此 Hess $F=-g$，而非 $+g$。此前的版本把符号写反，现已更正。')

open(dst, 'w', encoding='utf-8').write(t)
print('批次 1 完成;', n0, '->', len(t))
