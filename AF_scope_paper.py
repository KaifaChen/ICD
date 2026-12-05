# -*- coding: utf-8 -*-
r"""§9.4.7 补否证范围收窄（自然外幂 vs SM 作用）。"""
p = r'E:\LOGIC AI\_集成推导\信息约束动力学\信息约束动力学初探_论文_v7.0.md'
t = open(p, encoding='utf-8').read()
n0 = len(t)
old = '但这一接触点在代数层面不成立，必须如实记录两条否证：'
new = '但这一接触点在代数层面不成立，必须如实记录两条否证（下文）；这里先收窄否证的**范围**：被否证的是"把 $\\Lambda^\\bullet$ 的自然外幂作用 $\\pi(E_{ij})=a_i^{\\dagger}a_j$ 当作 $A_F$ 的双模"——该作用的交换子只有六维（块对角），order-zero 对任何 $J$ 都失败（残差 $4.00$）。而 $A_F$ 的**SM 作用**（按 $\\mathbf{16}$ 的 SM 分解：超荷相位、$SU(2)$ 二重态、$SU(3)$ 三重态）在同一个 $32$ 维空间上可构造，order-zero 的阿贝尔部分严格成立（残差 $0$），非阿贝尔部分由 CCM 的精确 $J$ 相位给出。因此准确的表述是：**自然外幂作用失败；SM 作用可以，但它是 CCM 的输入（超荷指派不是从 $\\Lambda^\\bullet$ 导出的）。**'
print('锚:', old in t)
t = t.replace(old, new, 1)
open(p, 'w', encoding='utf-8').write(t)
print('完成;', n0, '->', len(t))
