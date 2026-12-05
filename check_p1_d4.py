# -*- coding: utf-8 -*-
r"""直接核对 P1 比值与 D.4 数字的实际出现形式。"""
p = r"E:\LOGIC AI\_集成推导\信息约束动力学\信息约束动力学初探v7.1.md"
t = open(p, encoding='utf-8').read()
for s in [r'N_F/(2T_g)', r'N_F}{2T_g}', r'N_F/(4T_g)',
          r'5.6\times10^{-17}', r'6.2\times10^{-12}', r'5.6\times10^{-16}']:
    print(repr(s), '->', t.count(s))
i = t.find(r'5.6\times10^{-17}')
print()
print('D.4 上下文:', repr(t[max(0,i-120):i+160]))
