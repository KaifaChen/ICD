# -*- coding: utf-8 -*-
r"""三处真空白执行：交叉算符与 A_F 原则写入论文。"""
p = r'E:\LOGIC AI\_集成推导\信息约束动力学\信息约束动力学初探_论文_v7.0.md'
t = open(p, encoding='utf-8').read()
n0 = len(t)
def rep(a,b):
    global t
    if a in t:
        t=t.replace(a,b,1); print('  [OK]',a[:26])
    else:
        print('  [MISS]',a[:26])

# 1) §6.5.4：首个交叉算符
rep('分块对角的合拢。 统一作用量在最低阶是分块对角的：EH 对 $\\mathrm{Im}\\,Q$ 无源、YM 对 $\\mathrm{Re}\\,Q$ 无源（对称与反对称的缩并为零）。',
    '分块对角的合拢。 统一作用量在最低阶是分块对角的：EH 对 $\\mathrm{Im}\\,Q$ 无源、YM 对 $\\mathrm{Re}\\,Q$ 无源（对称与反对称的缩并为零）。首个非零的交叉算符是量纲六的 $\\mathrm{tr}(\\mathrm{Re}\\,Q\\,(\\mathrm{Im}\\,Q)^2)$；对单量子比特它给出解析式 $\\mathrm{tr}(g(\\mathrm{Im}\\,Q)^2)=-\\frac{1}{64}\\sin^2\\theta(1+\\sin^2\\theta)$（数值 $-0.0092,-0.0223,-0.0310$ 对应 $\\theta=0.7,1.1,1.5$）。**因此"分块对角"只是最低阶的陈述；交叉项在量纲六处非零。**')

# 2) §9.4.7：A_F 的选出原则
rep('本文与这一构造的对照如下。给定复化，本文的 $\\mathbf{16}=\\Lambda^{\\rm even}\\mathbb C^5$ 与 $A_F$ 的 $\\mathbf{16}$ 在维数上相同；但自然左作用与共轭作用在代数级不等价（$a=\\mathrm{diag}(1,2,3)$ 时 $\\Lambda^2(a)=\\mathrm{diag}(2,3,6)\\ne\\bar a$），因此标准谱三元组不能把 $\\mathbf{16}$ 承载为 $A_F$-双模。',
    '本文与这一构造的对照如下。给定复化，本文的 $\\mathbf{16}=\\Lambda^{\\rm even}\\mathbb C^5$ 与 $A_F$ 的 $\\mathbf{16}$ 在维数上相同；但自然左作用与共轭作用在代数级不等价（$a=\\mathrm{diag}(1,2,3)$ 时 $\\Lambda^2(a)=\\mathrm{diag}(2,3,6)\\ne\\bar a$），因此标准谱三元组不能把 $\\mathbf{16}$ 承载为 $A_F$-双模。\n\n$A_F$ 的因子结构有一个论文内的候选解释：24 势的 $(3,2)$ 真空给出的未破缺群是 $SU(3)\\times SU(2)\\times U(1)$（§5.5.3），而 $\\mathbb C\\oplus\\mathbb H\\oplus M_3$ 的规范群（内自同构的无迹部分）恰是同一个群。按"每因子恰给一个简单群"的最小性：$M_2$ 给 $SU(2)$ 但多带一个 $U(1)$，$\\mathbb H$ 给 $SU(2)$ 而不带多余 $U(1)$；$M_3$ 的 $U(3)$ 取整体给 $SU(3)$；$\\mathbb C$ 给 $U(1)$。因此 $\\mathbb C\\oplus\\mathbb H\\oplus M_3$ 是使 $\\mathcal G(A_F)=$ 未破缺群成立的最小有限代数。这把 $A_F$ 的**因子结构**从拼装变成"群决定代数"的候选原则；$A_F$ 的**作用**（表示）仍是失败的（左作用与共轭作用不等价）。')

open(p, 'w', encoding='utf-8').write(t)
print('完成;', n0, '->', len(t))
