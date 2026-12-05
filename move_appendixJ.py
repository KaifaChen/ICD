# -*- coding: utf-8 -*-
r"""把附录 J（白纸核对记录）移到附录 I 之后、代码可用性之前。"""
import os
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(D, '信息约束动力学初探_论文_v7.0.md')
t = open(p, encoding='utf-8').read()

# 取出附录 J 段
i = t.find('# 附录 J 白纸核对记录')
j = t.find('# AI 使用声明')
if i < 0 or j < i:
    print('未找到附录 J'); raise SystemExit
block = t[i:j].rstrip() + '\n\n'
t = t[:i] + t[j:]

# 插到代码可用性之前
k = t.find('# 代码可用性')
if k < 0:
    print('未找到代码可用性'); raise SystemExit
t = t[:k] + block + t[k:]
open(p, 'w', encoding='utf-8').write(t)
print('附录 J 已移位; 总字符:', len(t))
for l in t.split('\n'):
    if l.startswith('# '): print(' ', l)
