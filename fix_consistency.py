# -*- coding: utf-8 -*-
r"""自洽修正：
   1) 去掉全部粗体（内容不要粗体）；
   2) 重复式标签：第二个 5.1a → 5.1c；第二个 7.1 → 7.1d；
   3) 检查修完后的一致性。
"""
import os, re
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(D, '信息约束动力学初探_论文_v7.0.md')
t = open(p, encoding='utf-8').read()
n0 = len(t)

# 1) 去粗体：**...** → ...
before = t.count('**')
t = t.replace('**', '')
print(f'  粗体标记: {before} → {t.count("**")}')

# 2) 重复标签：按出现次序替换第二个
def fix_tag(t, tag, newtag):
    idxs = [m.start() for m in re.finditer(r'\\tag\{' + re.escape(tag) + r'\}', t)]
    if len(idxs) < 2:
        print(f'  [MISS] {tag}: 只出现 {len(idxs)} 次'); return t
    # 替换最后一个
    i = idxs[-1]
    t = t[:i] + '\\tag{' + newtag + '}' + t[i+len('\\tag{' + tag + '}'):]
    print(f'  [OK] {tag} → {newtag}')
    return t

t = fix_tag(t, '5.1a', '5.1c')
t = fix_tag(t, '7.1', '7.1d')

open(p, 'w', encoding='utf-8').write(t)
print('完成;', n0, '->', len(t))

# 3) 复检
tags = re.findall(r'tag\{([0-9A-Za-z.]+)\}', t)
from collections import Counter
dups = [k for k, v in Counter(tags).items() if v > 1]
print('重复标签:', dups)
lines = t.split('\n'); inb = False; bad = 0
for l in lines:
    if l.strip() == '$$': inb = not inb; continue
    if inb: continue
    if l.count('$') % 2: bad += 1
print('行内 $ 不配平:', bad, '; $$:', sum(1 for l in lines if l.strip()=='$$'), '; 粗体:', t.count('**'))
