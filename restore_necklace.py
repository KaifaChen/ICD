# -*- coding: utf-8 -*-
r"""修复我此前的过度修复：恢复四项链，改正第四个泛函的名称与定义（Hessian 型，非 Rao 测地）。
   语料依据：M_Q_definition L204-209（½d_F²=4I²R/(R²-I²)）；ICD_装配稿 L71（Rao vs Hessian 两泛函）；
   G2 审计 L55 / ICD_论文提纲 v1.1 L76 / KLF L101（Rao 形式反向，语料已标"需改"）。
   数值依据：corpus_necklace_check.py —— 语料闭式 0/5000 反例；Rao 形式 4820/5000 反例。
"""
import os
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(D, '信息约束动力学初探_论文_v7.0.md')
t = open(p, encoding='utf-8').read()
n0 = len(t)
def rep(a, b):
    global t
    if a in t:
        t = t.replace(a, b, 1); print('  [OK]', a[:44].replace('\n',' '))
    else:
        print('  [MISS]', a[:44].replace('\n',' '))

# 1) 恢复定理 3.1 为四项链，并改第四项名称
rep('''定理 3.1。设 $W$ 为非负矩阵，$a$ 与 $b$ 如上定义。则对每一条边有

$$
4\\mathcal{JS} \\le 4\\mathcal{H} \\le \\Delta\\mathcal{S}.
\\tag{3.6}
$$

这一不等式称为三项链。原来的四项链中还有第四环 $\\Delta\\mathcal{S}\\le\\frac12d_F^2$，但该环只在 $v$ 较小时成立：$\\Delta\\mathcal{S}$ 随 $v$ 无界增长，而 Fisher 距离的平方 $\\frac12d_F^2\\le\\pi^2/2$ 有上界，故 $v\\gtrsim0.8$ 时第四环不成立。因此本文只主张三项链。''',
'''定理 3.1。设 $W$ 为非负矩阵，$a$ 与 $b$ 如上定义。则对每一条边有

$$
4\\mathcal{JS} \\le 4\\mathcal{H} \\le \\Delta\\mathcal{S} \\le \\frac{1}{2}\\mathcal{F}_H.
\\tag{3.6}
$$

这一不等式称为四项链。第四项的 $\\mathcal{F}_H$ 是 Fisher–Hessian 泛函（不是 Fisher–Rao 测地距离）：

$$
\\frac12\\mathcal{F}_H \\equiv \\frac{4I^2R}{R^2-I^2} = 4s\\sinh^2 v\\cosh v,
\\tag{3.6a}
$$

其中 $R=(a+b)/2$、$I=(a-b)/2$、$\\chi=I/R=\\tanh v$。

需要特别说明两件事。

第一，第四项的选择不能换成 Fisher–Rao 测地距离。Rao 距离为 $d_F^{(R)}=2\\arcsin|\\chi|$，有上界 $\\pi$，故 $\\frac12(d_F^{(R)})^2\\le\\pi^2/2$；而 $\\Delta\\mathcal{S}=4R\\chi\\,\\mathrm{arctanh}\\,\\chi$ 随 $\\chi\\to1$ 无界，因此换上 Rao 形式后第四环会反向。语料中对此已有记录：整体自洽审计（G2）标注"四珠链方向相反，需改"；论文提纲 v1.1 标注"$\\frac12d_F^2$ 的闭式与精确 $4R\\arcsin^2\\chi$ 不符"；KLF 文档标注"精确形式给 $\\arcsin^2<\\chi\\,\\mathrm{arctanh}$，方向相反，需核对"。四项链之所以成立，是因为第四项取的是 Hessian 型（无界）而非 Rao 型（有界）。

第二，Rao 型与 Hessian 型是同一度量下的两个泛函：$d_F^{(R)}=\\arcsin\\chi$（测地长度）、$d_F^{(H)}=\\chi/\\sqrt{1-\\chi^2}$（弦长/局域）。本文的四项链用后者。''')

# 2) 3.5.2 的第四个表达式：改为 Hessian 型并注明
rep('''第四个是 Fisher 项。Fisher 距离刻画两个分布之间的统计距离。记 $\\chi = \\tanh v$，则两符号分布的 Fisher-Rao 距离为 $d_F = 2\\arcsin|\\chi|$。因此

$$
\\frac{1}{2}d_F^2 = 2\\arcsin^2(\\tanh v).
\\tag{3.13}
$$

注意：此量与 $s$ 无关，且满足 $\\frac12d_F^2\\le\\frac{\\pi^2}{2}$。此前的版本把该项写成 $4s\\sinh^2v\\cosh v$，该式在 $v$ 增大时无界，并非 Fisher 距离（例如 $s=0.4$、$v=2$ 时给 $79.18$，超过上限 $4.935$），现已更正。''',
'''第四个是 Fisher–Hessian 泛函。它的定义是

$$
\\frac{1}{2}\\mathcal{F}_H = \\frac{4I^2R}{R^2-I^2} = 4s\\sinh^2 v\\cosh v.
\\tag{3.13}
$$

这一量随 $\\chi\\to1$ 无界。它不是 Fisher–Rao 测地距离（后者为 $2\\arcsin|\\chi|$，有上界 $\\pi$）。两者是同一度量下的两个泛函：Rao 型是测地长度，Hessian 型是弦长；四项链的第四环只在 Hessian 型下成立（见定理 3.1 的说明）。''')

# 3) §8 的对应段
rep('''第四环 $\\Delta\\mathcal{S}\\le\\frac12d_F^2$ 已删除。原因是：以正确的 Fisher 距离 $\\frac12d_F^2=2\\arcsin^2(\\tanh v)\\le\\pi^2/2$ 计算，$\\Delta\\mathcal{S}$ 随 $v$ 无界增长，$v\\gtrsim0.8$ 时第四环不成立。''',
'''第四环 $\\Delta\\mathcal{S}\\le\\frac12\\mathcal{F}_H$ 在语料的 Hessian 型泛函下成立：对 5000 组随机 $(a,b)$，反例为零。若把第四项换成 Fisher–Rao 测地距离 $2\\arcsin^2(\\tanh v)$（有上界 $\\pi^2/2$），则出现大量反例（5000 组中 4820 组），这与语料 G2/KLF 文档标注的"方向相反，需改"一致。因此第四项必须取 Hessian 型；正文定理 3.1 已明确写出这一点。''')

# 4) 摘要与 §10.2 的"三项链"改回"四项链"
t = t.replace('三项链', '四项链')
print('  三项链→四项链 替换完成')

open(p, 'w', encoding='utf-8').write(t)
print('修复完成;', n0, '->', len(t))
