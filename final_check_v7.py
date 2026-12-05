# -*- coding: utf-8 -*-
r"""v7.0 终检：定理计数、公式完整性、结构。"""
import os, re
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(D, '信息约束动力学初探_论文_v7.0.md')
t = open(p, encoding='utf-8').read()
print('总字符:', len(t))
# 定理/命题/定义计数
for kind in ['定理', '命题', '定义', '假设']:
    nums = sorted(set(re.findall(kind + r'\s*([0-9]+\.[0-9]+)', t)))
    print(f'{kind}: {nums} (共 {len(nums)})')
# 矛盾检查
for pat in ['三项链的第四环', '四项链的第四环', '三项链中还有第四环']:
    print(pat, ':', t.count(pat))
# 结构
print('\n章节:')
for l in t.split('\n'):
    if l.startswith('# '):
        print(' ', l)
# 公式
lines = t.split('\n'); inb = False; bad = 0
for l in lines:
    if l.strip() == '$$':
        inb = not inb; continue
    if inb: continue
    if l.count('$') % 2: bad += 1
print('\n行内 $ 不配平:', bad, '; $$ 行数:', sum(1 for l in lines if l.strip()=='$$'))
# 关键撤回标记
for k in ['撤回', '降级', '修正']:
    print(f'"{k}" 出现:', t.count(k))
