# -*- coding: utf-8 -*-
p = r'E:\LOGIC AI\_集成推导\信息约束动力学\信息约束动力学初探_论文_v7.0.md'
t = open(p, encoding='utf-8').read()
for k in ['g_1(v)', 'partial_0W', 'f_{ij}', '本章的', '联合概率', '缺口', '三缺口']:
    print(repr(k), ':', t.count(k))
print()
i = t.find('附录 A.1')
print('APP A:', t[i:i+160].replace('\n', ' '))
print()
j = t.find('定理 4.1')
print('THM 4.1:', t[j:j+340].replace('\n', ' '))
print()
k = t.find('### 2.4.3')
print('2.4.3:', t[k:k+700].replace('\n', ' '))
