# -*- coding: utf-8 -*-
r"""§8.1.7 补注：6.2e-12 是有限差分值（解析值 5.6e-17 见 D.4）。"""
p = r"E:\LOGIC AI\_集成推导\信息约束动力学\信息约束动力学初探v7.1.md"
t = open(p, encoding='utf-8').read()
old = r'阿贝尔情形：$F=-2\,\mathrm{Im}\,Q$ 的残差为 $6.2\times10^{-12}$；'
new = r'阿贝尔情形：$F=-2\,\mathrm{Im}\,Q$ 的残差为 $6.2\times10^{-12}$（有限差分值；解析值为 $5.6\times10^{-17}$，见 D.4）；'
print('count', t.count(old))
if t.count(old) == 1:
    t = t.replace(old, new)
    print('[OK]')
open(p, 'w', encoding='utf-8', newline='').write(t)
print('chars', len(t))
