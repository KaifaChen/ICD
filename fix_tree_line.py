# -*- coding: utf-8 -*-
r"""修最后的逻辑树旧行，并检查修订记录的 A2 行。"""
import os, re
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(D, '信息约束动力学初探_论文_v7.0.md')
t = open(p, encoding='utf-8').read()

# 逻辑树行（用正则匹配行）
t2 = re.sub(r'2\.2 恒等式：四项链 4JS ≤ 4H ≤ ΔS（第四环已撤回）', '2.2 恒等式：四项链 4JS ≤ 4H ≤ ΔS ≤ ½ℱ_H', t)
if t2 != t:
    print('逻辑树行已替换')
    t = t2
else:
    print('逻辑树行未匹配')

# 检查修订记录 A2 行
i = t.find('A2 ')
if i >= 0:
    print('修订记录 A2 行:', repr(t[i:i+90]))

open(p, 'w', encoding='utf-8').write(t)
print('总字符:', len(t))
