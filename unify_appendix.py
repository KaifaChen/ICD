# -*- coding: utf-8 -*-
r"""统一附录标题层级：A/B/C 由 H2 改为 H1，与 D–H 一致。"""
p = r'E:\LOGIC AI\_集成推导\信息约束动力学\信息约束动力学初探_论文_v6.0.md'
t = open(p, encoding='utf-8').read()
for a in ['A 证明细节', 'B 数值方法', 'C 脚本说明']:
    t = t.replace(f'## 附录 {a}', f'# 附录 {a}', 1)
open(p, 'w', encoding='utf-8').write(t)
print('附录层级已统一')
for l in t.split('\n'):
    if l.startswith('# 附录'):
        print(' ', l)
