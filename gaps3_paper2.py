# -*- coding: utf-8 -*-
r"""§9.4.7 补 A_F 因子结构原则；去粗体。"""
p = r'E:\LOGIC AI\_集成推导\信息约束动力学\信息约束动力学初探_论文_v7.0.md'
t = open(p, encoding='utf-8').read()
n0 = len(t)
old = '但这一接触点在代数层面不成立，必须如实记录两条否证：'
new = '''但这一接触点在代数层面不成立，必须如实记录两条否证（下文）。这里先补一条结构观察：$A_F$ 的因子结构有一个论文内的候选解释。24 势的 $(3,2)$ 真空给出的未破缺群是 $SU(3)\\times SU(2)\\times U(1)$（§5.5.3），而 $\\mathbb C\\oplus\\mathbb H\\oplus M_3$ 的规范群（内自同构的无迹部分）恰是同一个群。按"每因子恰给一个简单群"的最小性：$M_2$ 给 $SU(2)$ 但多带一个 $U(1)$，$\\mathbb H$ 给 $SU(2)$ 而不带多余 $U(1)$；$M_3$ 的 $U(3)$ 取整体给 $SU(3)$；$\\mathbb C$ 给 $U(1)$。因此 $\\mathbb C\\oplus\\mathbb H\\oplus M_3$ 是使 $\\mathcal G(A_F)=$ 未破缺群成立的最小有限代数。这把 $A_F$ 的因子结构从拼装变成"群决定代数"的候选原则；$A_F$ 的作用（表示）仍是失败的。

'''
print('锚:', old in t)
t = t.replace(old, new, 1)
t = t.replace('**', '')
open(p, 'w', encoding='utf-8').write(t)
print('完成;', n0, '->', len(t), '; 粗体:', t.count('**'))
