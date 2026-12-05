# -*- coding: utf-8 -*-
r"""论文状态快照。"""
import os, re
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(D, '信息约束动力学初探_论文_v7.0.md')
t = open(p, encoding='utf-8').read()
lines = t.split('\n')
inb = False; bad = 0
for l in lines:
    if l.strip() == '$$':
        inb = not inb; continue
    if inb: continue
    if l.count('$') % 2: bad += 1

print('文件: 信息约束动力学初探_论文_v7.0.md')
print('字符数:', len(t))
print('行数:', len(lines))
print('行内 $ 不配平:', bad, '/ $$ 定界符:', sum(1 for l in lines if l.strip()=='$$'))
print('章节数:', sum(1 for l in lines if l.startswith('# ')))
print()
# 章标题
print('结构:')
for l in lines:
    if l.startswith('# '): print('  ', l[2:])
print()
# 会计
print('会计:')
ab = t.find('全文的定理分核心与基础两组')
print('  摘要:', t[ab:ab+120].split('\n')[0])
i = t.find('## 10.2 完整性核算')
seg = t[i:i+3000]
m = re.search(r'核心定理共(\S+?)项', seg)
print('  核心定理:', m.group(1) if m else '?')
print('  核心表行数:', sum(1 for l in seg.split('\n') if l.startswith('| ') and ('定理 ' in l)))
print('  假设:', '标度律' in seg)
print('  输入八项:', '八项' in seg)
print('  开放问题:', '两项' in seg)
print()
# 关键内容
keys = ['四项链（第四环改为 Fisher–Hessian', 'C-J3 自动机', '命题 5.1', '定理 4.6（复结构，环状构造）',
        '两层核的计算', '四重 no-go', '自相似亚稳层级', '白纸核对记录',
        'Wess–Zumino', 'Stokes', 'Landauer', 'canonical 张量化', 'SDC']
print('关键内容:')
for k in keys:
    print(f'  {k}: {"有" if k in t else "无"}')
print()
# 状态词计数
for w in ['撤回', '降级', '修正（', '恢复']:
    print(f'  "{w}":', t.count(w))
