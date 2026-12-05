# -*- coding: utf-8 -*-
r"""找出行内 $ 不配平的行并修复。"""
import os
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(D, '信息约束动力学初探_论文_v7.0.md')
t = open(p, encoding='utf-8').read()
lines = t.split('\n')
inb = False
bad = []
for i, l in enumerate(lines):
    if l.strip() == '$$':
        inb = not inb
        continue
    if inb:
        continue
    if l.count('$') % 2:
        bad.append((i, l))
print('不配平行数:', len(bad))
for i, l in bad:
    print(i+1, ':', repr(l[:200]))

# 修复：把 \lVert / \rVert 附近的坏转义补正（若存在）
for i, l in bad:
    l2 = l
    if '\\lVert' in l2:
        # 检查 \lVert 与 \rVert 配对
        pass
    # 常见原因：文本里有单独的 $ 或 \$
    print('修复建议:', repr(l2[:200]))
